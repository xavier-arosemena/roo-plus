import axios from "axios"

import { lMStudioDefaultModelInfo, providerIdentifiers } from "@roo-code/types"

import { forceFullModelDetailsLoad, getLMStudioModels, hasLoadedFullDetails, parseLMStudioModel } from "../lmstudio"

const mockFlushModels = vi.hoisted(() => vi.fn())

vi.mock("../modelCache", () => ({
	flushModels: mockFlushModels,
	getModels: vi.fn(),
}))

vi.mock("axios")
const mockedAxios = axios as any

describe("LMStudio Fetcher (HTTP)", () => {
	beforeEach(() => {
		vi.clearAllMocks()
	})

	describe("parseLMStudioModel", () => {
		it("uses the loaded context length and vision flag for a loaded vlm", () => {
			const raw = {
				id: "qwen2-vl-7b-instruct",
				type: "vlm",
				publisher: "mlx-community",
				quantization: "4bit",
				state: "loaded",
				max_context_length: 32768,
				loaded_context_length: 20000,
			}

			const result = parseLMStudioModel(raw)

			expect(result).toEqual({
				...lMStudioDefaultModelInfo,
				description: "qwen2-vl-7b-instruct - mlx-community - 4bit",
				contextWindow: 20000,
				supportsPromptCache: true,
				supportsImages: true,
				maxTokens: 20000,
			})
		})

		it("falls back to max_context_length for a not-loaded llm", () => {
			const result = parseLMStudioModel({
				id: "meta-llama-3.1-8b-instruct",
				type: "llm",
				state: "not-loaded",
				max_context_length: 131072,
			})

			expect(result.contextWindow).toBe(131072)
			expect(result.maxTokens).toBe(131072)
			expect(result.supportsImages).toBe(false)
		})
	})

	describe("getLMStudioModels", () => {
		const baseUrl = "http://localhost:1234"

		it("keys models by id, filters embeddings, and records loaded state", async () => {
			mockedAxios.get.mockResolvedValueOnce({
				data: {
					data: [
						{ id: "llm-a", type: "llm", state: "not-loaded", max_context_length: 8192 },
						{
							id: "vlm-b",
							type: "vlm",
							state: "loaded",
							max_context_length: 32768,
							loaded_context_length: 16000,
						},
						{ id: "emb-c", type: "embeddings", state: "not-loaded", max_context_length: 2048 },
					],
				},
			})

			const result = await getLMStudioModels(baseUrl)

			expect(mockedAxios.get).toHaveBeenCalledWith(`${baseUrl}/api/v0/models`)
			expect(Object.keys(result)).toEqual(["llm-a", "vlm-b"])
			expect(result["vlm-b"].supportsImages).toBe(true)
			expect(hasLoadedFullDetails("vlm-b")).toBe(true)
			expect(hasLoadedFullDetails("llm-a")).toBe(false)
		})

		it("falls back to /v1/models when /api/v0/models is unavailable", async () => {
			mockedAxios.get.mockRejectedValueOnce(new Error("not found"))
			mockedAxios.get.mockResolvedValueOnce({ data: { data: [{ id: "model-x", object: "model" }] } })

			const result = await getLMStudioModels(baseUrl)

			expect(mockedAxios.get).toHaveBeenCalledWith(`${baseUrl}/api/v0/models`)
			expect(mockedAxios.get).toHaveBeenCalledWith(`${baseUrl}/v1/models`)
			expect(Object.keys(result)).toEqual(["model-x"])
		})

		it("returns an empty map for an invalid URL without making requests", async () => {
			const result = await getLMStudioModels("not a valid URL")

			expect(result).toEqual({})
			expect(mockedAxios.get).not.toHaveBeenCalled()
		})

		it("swallows connection-refused and returns an empty map", async () => {
			// Both the native and fallback requests are refused when the server is down.
			mockedAxios.get.mockRejectedValue(Object.assign(new Error("refused"), { code: "ECONNREFUSED" }))
			const warn = vi.spyOn(console, "warn").mockImplementation(() => {})

			const result = await getLMStudioModels(baseUrl)

			expect(result).toEqual({})
			expect(warn).toHaveBeenCalledWith(`Error connecting to LMStudio at ${baseUrl}`)
			warn.mockRestore()
		})
	})

	describe("forceFullModelDetailsLoad", () => {
		it("refreshes the model, flushes the cache, and records full details", async () => {
			const baseUrl = "https://securehost:4321"
			const modelId = "mistralai/devstral-small-2505"
			mockedAxios.get.mockResolvedValueOnce({ data: { id: modelId } })
			mockFlushModels.mockResolvedValueOnce(undefined)

			expect(hasLoadedFullDetails(modelId)).toBe(false)

			await forceFullModelDetailsLoad(baseUrl, modelId)

			expect(mockedAxios.get).toHaveBeenCalledWith(`${baseUrl}/api/v0/models/${encodeURIComponent(modelId)}`)
			expect(mockFlushModels).toHaveBeenCalledWith({ provider: providerIdentifiers.lmstudio, baseUrl }, true)
			expect(hasLoadedFullDetails(modelId)).toBe(true)
		})
	})
})
