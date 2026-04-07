# Criptografador/Descriptografador de Arquivos

Este programa permite criptografar e descriptografar qualquer arquivo usando uma senha.

## Instalação

1. Instale as dependências:
   ```
   pip install -r requirements.txt
   ```

## Uso

### Criptografar um arquivo
```
python main.py encrypt caminho/para/arquivo senha
```
Isso criará um arquivo criptografado com extensão `.enc`.

### Descriptografar um arquivo
```
python main.py decrypt caminho/para/arquivo.enc senha
```
Isso criará o arquivo original sem a extensão `.enc`.

## Notas
- Use uma senha forte e lembre-se dela, pois é necessária para descriptografar.
- O programa usa criptografia simétrica com chave derivada da senha.
- Arquivos criptografados têm extensão `.enc` adicionada.