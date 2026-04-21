import json

import mysql.connector


connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="D@rsh123",
    database="ai_code_studio",
)

cursor = connection.cursor()


def save_submission(code, language):
    query = """
    INSERT INTO code_submissions (code_input, language)
    VALUES (%s, %s)
    """
    cursor.execute(query, (code, language))
    connection.commit()
    return cursor.lastrowid


def save_ai_output(submission_id, analysis_type, output):
    query = """
    INSERT INTO ai_analysis (submission_id, analysis_type, ai_output)
    VALUES (%s, %s, %s)
    """
    cursor.execute(query, (submission_id, analysis_type, output))
    connection.commit()


def save_metrics(submission_id, tokens, complexity, funcs, classes):
    query = """
    INSERT INTO code_metrics (submission_id, token_count, complexity, function_count, class_count)
    VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(query, (submission_id, tokens, complexity, funcs, classes))
    connection.commit()


def save_similarity(code1, code2, tfidf, semantic):
    query = """
    INSERT INTO similarity_results (code1, code2, tfidf_score, semantic_score)
    VALUES (%s, %s, %s, %s)
    """
    cursor.execute(query, (code1, code2, tfidf, semantic))
    connection.commit()


def get_history():
    query = """
    SELECT submission_id, language, code_input, created_at
    FROM code_submissions
    ORDER BY submission_id DESC
    LIMIT 10
    """
    cursor.execute(query)
    return cursor.fetchall()


def save_embedding(submission_id, embedding):
    query = """
    INSERT INTO code_embeddings (submission_id, embedding)
    VALUES (%s, %s)
    """
    cursor.execute(query, (submission_id, json.dumps(embedding.tolist())))
    connection.commit()


def get_all_embeddings():
    cursor.execute("SELECT submission_id, embedding FROM code_embeddings")
    return cursor.fetchall()


def get_code_by_id(submission_id):
    query = """
    SELECT code_input FROM code_submissions
    WHERE submission_id = %s
    """
    cursor.execute(query, (submission_id,))
    return cursor.fetchone()
