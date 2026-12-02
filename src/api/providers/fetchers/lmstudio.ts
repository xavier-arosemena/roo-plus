import axios from "axios"

import { type ModelInfo, lMStudioDefaultModelInfo, providerIdentifiers } from "@roo-code/types"

import { flushModels } from "./modelCache"

const modelsWithLoadedDetails = new Set<string>()

export const hasLoadedFullDetails = (modelId: string): boolean => modelsWithLoadedDetails.has(modelId)

/**
 * A model entry as returned by LM Studio's native REST API (`GET /api/v0/models`).
 * Replaces the removed `@lmstudio/sdk` (which pinned zod 3 and is incompatible
 * with the repo-wide zod 4 migration). The native endpoint lists both loaded and
 * downloaded models in one call, including the runtime context length.
 */
interface LmStudioApiModel {
	id: string
	type?: string
	state?: string
	publisher?: string
	quantization?: string
	max_context_length?: number
	loaded_context_length?: number
}

const isChatModel = (model: LmStudioApiModel): boolean => model.type !== "embeddings"

export const parseLMStudioModel = (rawModel: LmStudioApiModel): ModelInfo => {
	// Prefer the runtime context length of a loaded model; fall back to the
	// model's maximum, then to the shared default.
	const contextLength =
		rawModel.loaded_context_length ?? rawModel.max_context_length ?? lMStudioDefaultModelInfo.contextWindow
	const supportsImages = rawModel.type === "vlm"

	return Object.assign({}, lMStudioDefaultModelInfo, {
		description: [rawModel.id, rawModel.publisher, rawModel.quantization].filter(Boolean).join(" - "),
		contextWindow: contextLength,
		supportsPromptCache: true,
		supportsImages,
		maxTokens: contextLength,
	})
}

/**
 * Fetches the list of LM Studio models keyed by the identifier used by its
 * OpenAI-compatible endpoints (the `id` field, which is also what
 * `/v1/chat/completions` accepts as `model`). Uses the native `/api/v0/models`
 * endpoint when available for context/vision metadata, falling back to the
 * OpenAI-compatible `/v1/models` listing (ids only) for older servers.
 */
export async function getLMStudioModels(baseUrl = "http://localhost:1234"): Promise<Record<string, ModelInfo>> {
	// clear the set of models that have full details loaded
	modelsWithLoadedDetails.clear()
	// clearing the input can leave an empty string; use the default in that case
	baseUrl = baseUrl === "" ? "http://localhost:1234" : baseUrl

	const models: Record<string, ModelInfo> = {}

	try {
		if (!URL.canParse(baseUrl)) {
			return models
		}

		let apiModels: LmStudioApiModel[]
		try {
			const response = await axios.get(`${baseUrl}/api/v0/models`)
			const data = response.data as { data?: unknown[] } | undefined
			const list = Array.isArray(data?.data) ? data.data : []
			apiModels = list.flatMap((m) => {
				if (typeof m !== "object" || m === null) {
					return []
				}
				const model = m as LmStudioApiModel
				return typeof model.id === "string" && isChatModel(model) ? [model] : []
			})
		} catch {
			// Older LM Studio builds may not expose /api/v0/models; fall back to
			// the OpenAI-compatible listing, which only carries ids.
			const response = await axios.get(`${baseUrl}/v1/models`)
			const data = response.data as { data?: unknown[] } | undefined
			const list = Array.isArray(data?.data) ? data.data : []
			apiModels = list.flatMap((m) => {
				if (typeof m !== "object" || m === null) {
					return []
				}
				const id = (m as { id?: unknown }).id
				return typeof id === "string" ? [{ id }] : []
			})
		}

		for (const model of apiModels) {
			models[model.id] = parseLMStudioModel(model)
			if (model.state === "loaded") {
				modelsWithLoadedDetails.add(model.id)
			}
		}
	} catch (error) {
		if ((error as { code?: unknown })?.code === "ECONNREFUSED") {
			console.warn(`Error connecting to LMStudio at ${baseUrl}`)
		} else {
			console.error(
				`Error fetching LMStudio models: ${JSON.stringify(error, Object.getOwnPropertyNames(error), 2)}`,
			)
		}
	}

	return models
}

export const forceFullModelDetailsLoad = async (baseUrl: string, modelId: string): Promise<void> => {
	try {
		// Refresh the individual model's metadata (and confirm the server is
		// reachable). LM Studio loads the model on first use; there is no
		// documented REST endpoint to force a load, so this refreshes details
		// rather than driving a websocket load like the removed SDK did.
		await axios.get(`${baseUrl}/api/v0/models/${encodeURIComponent(modelId)}`)
		// Flush and refresh cache to get updated model details
		await flushModels({ provider: providerIdentifiers.lmstudio, baseUrl }, true)

		// Mark this model as having full details loaded.
		modelsWithLoadedDetails.add(modelId)
	} catch (error) {
		if ((error as { code?: unknown })?.code === "ECONNREFUSED") {
			console.warn(`Error connecting to LMStudio at ${baseUrl}`)
		} else {
			console.error(
				`Error refreshing LMStudio model details: ${JSON.stringify(error, Object.getOwnPropertyNames(error), 2)}`,
			)
		}
	}
}
