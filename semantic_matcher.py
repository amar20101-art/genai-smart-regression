import pandas as pd
from sentence_transformers import SentenceTransformer, util

class SemanticMatcher:
    def __init__(self, testbed_csv: str):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.testbed = pd.read_csv(testbed_csv)

        self.test_texts = (
            self.testbed["TestName"] + " - " + self.testbed["Description"]
        )

        self.embeddings = self.model.encode(
            self.test_texts.tolist(),
            convert_to_tensor=True
        )

    def rank_tests(self, issue_summary: str, top_k: int):
        query_embedding = self.model.encode(
            issue_summary, convert_to_tensor=True
        )

        scores = util.cos_sim(query_embedding, self.embeddings)[0]
        top_results = scores.topk(top_k)

        results = []
        for score, idx in zip(top_results.values, top_results.indices):
            idx = int(idx)
            results.append({
                "TestName": self.testbed.iloc[idx]["TestName"],
                "Score": float(score)
            })
        return results
