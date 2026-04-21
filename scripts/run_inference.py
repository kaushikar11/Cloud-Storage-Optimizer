from src.pipelines.inference_pipeline import run

result = run("file_demo", {
    "recency_score":   1 / (3 + 1),
    "frequency_score": 15 * 0.7 + 40 * 0.3,
    "size_bucket":     1
})
print(result)