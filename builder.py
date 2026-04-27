import json

def build_dpo_dataset(conn, output_path="dpo_pairs.jsonl"):
    sql = """
    SELECT p.text AS prompt,
           r_win.content AS chosen,
           r_lose.content AS rejected
    FROM preference_pairs pp
    JOIN prompts p ON pp.prompt_id = p.id
    JOIN llm_responses r_win ON pp.winner_id = r_win.id
    JOIN llm_responses r_lose ON pp.loser_id = r_lose.id
    WHERE pp.confidence >= 0.7
    ORDER BY pp.created_at DESC
    """

    with conn.cursor() as cur:
        cur.execute(sql)
        rows = cur.fetchall()

    with open(output_path, "w") as f:
        for prompt, chosen, rejected in rows:
            f.write(json.dumps({
                "prompt": prompt,
                "chosen": chosen,
                "rejected": rejected
            }) + "\n")

    print(f"Saved {len(rows)} DPO pairs to {output_path}")