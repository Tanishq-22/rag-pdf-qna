from sentence-transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "Refunds are processed within 7 days of the return request.",
    "The security deposit is equal to two months of rent.",
    "Our office is open from Monday to Friday, 9 AM to 5 PM.",
    "You can cancel your subscription at any time from the settings page.",
    "Python is a popular programming language for AI.",
    "The warranty covers manufacturing defects for one year.",
    "Employees get 20 days of paid leave per year.",
    "The company was founded in 2010 in Mumbai.",
    "Passwords must contain at least 8 characters.",
    "Pizza is best served hot with extra cheese.",
]

sentence_embeddings = model.encode(sentences)

query = "How do I get my money back?"
query_embedding = model.encode(query)

scores = util.cos_sim(query_embedding, sentence_embeddings)[0]

ranked = sorted(zip(scores.tolist(), sentences), reverse=True)

print("Query:", query)
for score, sentence in ranked:
    print(f"{score:.3f}  {sentence}")