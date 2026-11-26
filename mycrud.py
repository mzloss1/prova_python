class MyCrud:
  def __init__(self, banco):
    import sqlite3
    
    self.conexao = sqlite3.connect(banco)
    self.cursor = self.conexao.cursor()
  
  def fecharDB(self):
    self.conexao.close()
  
  def criarTabela(self, dados):
    tabela = dados['tabela']
    campos = []
    
    for campo, tipo in dados['campos'].items():
      campos.append(f"{campo} {tipo}")
    
    sql_campos = ", ".join(campos)
    
    sql = f"""
      CREATE TABLE IF NOT EXISTS {tabela} (
      id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
      {sql_campos}
      );
    """
    
    self.cursor.execute(sql)
    print(f"Tabela {tabela} criada com sucesso!")
  

  def selecionar(self, dados):
    tabela = dados['tabela']
    
    sql = f"""
      SELECT * FROM {tabela};
    """
    
    resultado = self.cursor.execute(sql)
    return resultado.fetchall()
  
  def inserir(self, dados):
    tabela = dados['tabela']
    
    campos = ", ".join(dados['campos'].keys())
    valores = tuple(dados['campos'].values())
    placeholders = ", ".join(["?"] * len(valores))
    
    sql = f"""
      INSERT INTO {tabela}
      ({campos})
      VALUES ({placeholders});
    """
    
    self.cursor.execute(sql, valores)
    self.conexao.commit()
    print("Registro inserido com sucesso!")


  def alterar(self, dados):
    tabela = dados['tabela']
    
    campos = []
    
    for campo in dados['campos'].keys():
      campos.append(f"{campo} = ?")
    
    sql_campos = ", ".join(campos)
    
    valores = list(dados['campos'].values())
    valores.append(dados['id'])
    
    sql = f"""
      UPDATE {tabela}
      SET {sql_campos}
      WHERE id = ?;
    """
    
    self.cursor.execute(sql, tuple(valores))
    self.conexao.commit()
    print("Registro alterado com sucesso!")
  
  def deletar(self, dados):
    tabela = dados['tabela']
    
    sql = f"""
    DELETE FROM {tabela}
    WHERE id = ?;
    """
    
    self.cursor.execute(sql, (dados['id'],))
    self.conexao.commit()
    print("Registro removido com sucesso!")
