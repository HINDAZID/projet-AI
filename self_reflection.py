def auto_correct(answer, context, llm_func):
    corrected = llm_func(f"Corrige cette réponse si nécessaire: {answer}")
    return corrected

def self_reflection(answer, question, llm_func):
    final = llm_func(f"Réfléchis et améliore cette réponse: {answer}")
    return final
