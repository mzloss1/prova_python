from mycrud import MyCrud
db = MyCrud("escola.db")
dados_tabela = {
    'tabela': 'alunos',
    'campos': {
        'matricula': 'INTEGER',
        'nome': 'TEXT',
        'curso': 'TEXT',
        'nota': 'REAL'
       }
}
db.criarTabela(dados_tabela)

while True:
    print('''
===== SISTEMA ACADÊMICO =====
  1 - Cadastrar aluno
  2 - Listar alunos
  3 - Buscar aluno
  4 - Exibir estatísticas
  5 - Sair
  Escolha uma opção:
  ''')
    try:
        opcao = int(input('escolha uma opção -> '))
    except ValueError:
        print("\n[!] Por favor, digite um número válido.\n")
        continue

    if opcao == 5:
        db.fecharDB()
        print("\nSaindo do sistema... Até logo!")
        break

    elif opcao == 1:
        print("\n--- Cadastrar aluno ---")
        try:
            matricula = int(input('digite a matricula: '))
        except ValueError:
            print("\n[!] Erro: a matrícula deve conter apenas números.\n")
            continue

        nome = input('digite o nome: ')
        curso = input('digite o curso: ')
        try:
            nota = float(input('digite a nota: '))
        except ValueError:
            print("\n[!] Erro: digite uma nota válida (ex: 7.5).\n")
            continue

        dados = {
            'tabela': 'alunos',
            'campos': {
                'matricula': matricula,
                'nome': nome,
                'curso': curso,
                'nota': nota
                }
            }
        db.inserir(dados)

    elif opcao == 2:
        print("\n--- Lista de Alunos ---")
        dados = {
            'tabela': 'alunos',
            'campos': {
                'todos': '*',
            }
}
registros = db.selecionar(dados)

        if not registros:
            print("Nenhum aluno cadastrado.")
        else:
            for id _aluno, matricula, nome, curso. nota in registros:
                        print(f"ID: {id_aluno} | Matricula: {matricula} | Nome: {nome} | Curso: {curso}| Nota: {nota} ")

    elif opcao == 3:
        print("\n--- Buscar Aluno ---")
        try:
            busca_mat = int(input('Digite a matrícula do aluno que deseja buscar: '))
        except ValueError:
            print("\n[!] Erro: digite apenas números para a matrícula.\n")
            continue

        cursor.execute(
            "SELECT matricula, nome, curso, nota FROM alunos WHERE matricula = ?",
            (busca_mat,)
        )
        aluno = cursor.fetchone()

        if aluno:
            matricula, nome, curso, nota = aluno
            print("\n-> Aluno encontrado:")
            print(f"   Nome: {nome}")
            print(f"   Matrícula: {matricula}")
            print(f"   Curso: {curso}")
            print(f"   Nota: {nota}\n")
        else:
            print("\n[!] Nenhum aluno encontrado com essa matrícula.\n")

    elif opcao == 4:
        print("\n--- Estatísticas da Turma ---")
        cursor.execute("SELECT nota FROM alunos")
        notas = [linha[0] for linha in cursor.fetchall()]

        if not notas:
            print("Não há alunos cadastrados para calcular estatísticas.")
        else:
            total_alunos = len(notas)
            media_geral = sum(notas) / total_alunos
            maior_nota = max(notas)
            menor_nota = min(notas)
            aprovados = sum(1 for n in notas if n >= 6.0)

            print(f"Total de alunos cadastrados: {total_alunos}")
            print(f"Média geral das notas: {media_geral:.2f}")
            print(f"Maior nota: {maior_nota}")
            print(f"Menor nota: {menor_nota}")
            print(f"Alunos com nota >= 6.0: {aprovados}\n")

    else:
        print("\n[!] Opção inválida! Escolha um número entre 1 e 5.\n")
