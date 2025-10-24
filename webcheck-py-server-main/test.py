query = ("SELECT answer_id, question_id, user_id, content, update_time, score, submit_times "
         "FROM answers "
         "WHERE question_id = %(question_id)s")

print(query)