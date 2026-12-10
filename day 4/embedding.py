from sentence_transformers import SentenceTransformer, util


model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


def main():
    sentencs = [
        "I love python",
        "I like coing",
        "I want to be programmer",
        "I play football"
    ]

    query = input("Enter your query : ")

    sentencs_embedding = model.encode(sentencs)
    query_embeddings = model.encode(query)

    similarity = util.cos_sim(
        # query_embeddings,
        sentencs_embedding[0],
        sentencs_embedding[3],
    )
    # print(sentencs_embedding)
    print("---------------------\n")
    # print(query_embeddings)
    print("---------------------\n")
    print(similarity)

    semantic = util.semantic_search(
        query_embeddings,
        sentencs_embedding,
        top_k=1
    )

    index = semantic[0][0]["corpus_id"]
    score = semantic[0][0]["score"]
    print("------------------------\n\n")

    print(f"best math with : {sentencs[index]}")
    print(f"Score : {score}")


if __name__ == "__main__":
    main()
