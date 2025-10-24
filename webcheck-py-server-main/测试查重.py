import re
import requests
import mysql.connector
from utils.connection import connect_mysql


def get_question_ids():
    cnx = connect_mysql()
    cursor = cnx.cursor()

    query = "SELECT question_id FROM question"
    cursor.execute(query)
    question_ids = [row[0] for row in cursor.fetchall()]

    cursor.close()
    cnx.close()

    return question_ids


def test_check_similarity_api():
    question_ids = get_question_ids()
    print(f"question_ids: {question_ids}")
    for question_id in question_ids:
        url = f"http://localhost:5540/check_similarity"
        payload = {'questionId': question_id}
        response = requests.post(url, json=payload)

        if response.status_code == 200:
            print(f"Success: Check similarity for question_id {question_id}")
        else:
            print(
                f"Error: Failed to check similarity for question_id {question_id}, Status Code: {response.status_code}, Response: {response.text}")


# if __name__ == '__main__':
#     test_check_similarity_api()


input_string = """Message: javascript error: x is not defined
(xxxxxxxxe
ewe
"""

# 使用正则表达式提取括号前的内容
match = re.search(r'(.+?)\(', input_string, re.DOTALL)
# match = re.search(r'(.+?)\(', input_string)

if match:
    content_before_bracket = match.group(1)
    print(content_before_bracket)
else:
    print("No match found")
