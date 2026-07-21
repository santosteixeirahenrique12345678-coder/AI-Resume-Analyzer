print("===================================")
print("      AI Resume Analyzer")
print("===================================")

cv = input("Cole aqui o texto do seu CV:\n\n")

job = input("\nCole aqui a descrição da vaga:\n\n")

print("\n-----------------------------")
print("CV recebido!")
print("Descrição da vaga recebida!")
print("-----------------------------")

print("\nTamanho do CV:", len(cv), "caracteres")
print("Tamanho da vaga:", len(job), "caracteres")

skills = [
    "python",
    "github",
    "english",
    "communication",
    "customer support",
    "artificial intelligence",
    "problem solving",
    "teamwork"
]

print("\n===== RESULTADO =====\n")

found = 0
missing = []

cv_lower = cv.lower()

for skill in skills:
    if skill in cv_lower:
        found += 1
    else:
        missing.append(skill)

score = int((found / len(skills)) * 100)

print("Compatibility Score:", score, "%")

print("\nSkills encontradas:")
for skill in skills:
    if skill in cv_lower:
        print("✓", skill)

print("\nSkills em falta:")
for skill in missing:
    print("✗", skill)
