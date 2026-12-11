# Desafio Prompt Engineering · Rocketseat

Resolução das quatro questões do [enunciado original](https://docs-rocketseat.notion.site/Desafio-Prompt-Engineering-195395da5770805dbd67e3bd6f2d3fcc). Os prompts foram formulados e respondidos com o ChatGPT. Cada questão registra a técnica escolhida, o prompt reutilizável e a resposta.

## 1. Como o ray tracing calcula a cor de um pixel?

**Técnica — CIDI (Contexto, Instrução, Detalhes e Input).** O contexto calibra a explicação, e o cenário de entrada permite mostrar como visibilidade e material afetam o resultado.

> **Contexto:** Estou aprendendo computação gráfica e conheço vetores e RGB.  
> **Instrução:** Explique como um renderizador por ray tracing calcula a cor de um pixel.  
> **Detalhes:** Organize a explicação do raio primário à cor final. Cubra a primeira interseção, o fundo, a iluminação direta e as sombras, os raios secundários e múltiplas amostras. Diferencie uma ilustração simplificada de um cálculo físico.  
> **Input:** Considere uma esfera vermelha difusa, uma luz branca e um objeto que pode bloquear a luz. Dê um exemplo numérico em RGB linear e indique suas hipóteses.

**Resposta.** A câmera gera um raio que passa por uma amostra do pixel. O renderizador procura a interseção mais próxima à frente da câmera. Se o raio escapar, usa a radiância do ambiente nessa direção ou a cor de fundo configurada. Se atingir uma superfície, usa o ponto de impacto, a normal e as propriedades do material para calcular a luz que sai na direção da câmera.

Para calcular a contribuição direta da luz, o renderizador verifica se o caminho até a fonte está livre com um raio de sombra. A contribuição depende da intensidade da luz, do ângulo de incidência e da resposta do material. Raios secundários podem trazer contribuições de reflexos, refrações e, dependendo do integrador, iluminação indireta. Cada contribuição é ponderada de acordo com o modelo de transporte de luz. O renderizador limita a profundidade ou usa um critério probabilístico para terminar caminhos.

Num exemplo difuso simplificado, suponha refletância RGB linear `(0,8; 0,1; 0,1)`, luz branca com fator unitário que já incorpora intensidade, distância e normalização difusa, e cosseno de incidência `0,5`. Com a luz visível, a contribuição direta é `(0,4; 0,05; 0,05)`. Se um objeto bloquear a fonte, essa contribuição direta é zero. Emissão ou iluminação indireta ainda podem contribuir. Por fim, em um filtro de média simples, o renderizador tira a média das amostras do pixel em espaço linear e aplica a transformação de exibição apropriada.

Referência técnica: [pbrt, introdução ao ray tracing](https://pbr-book.org/4ed/Introduction/Photorealistic_Rendering_and_the_Ray-Tracing_Algorithm).

## 2. Como decompor 142.981?

**Técnica — Few-shot.** Exemplos fixam a convenção brasileira, o valor posicional e o tratamento do dígito zero.

> Interprete o ponto como separador de milhares (pt-BR). Decomponha o número-alvo em parcelas por valor posicional. Mostre uma tabela com algarismo, ordem e valor, depois confirme pela soma. Exemplos: 3.402 = 3.000 + 400 + 2 (a ordem das dezenas vale zero). 57.316 = 50.000 + 7.000 + 300 + 10 + 6. Número-alvo: 142.981.

**Resposta.** Da esquerda para a direita, cada algarismo multiplica uma potência de 10.

| Algarismo | Ordem | Valor |
| --- | --- | ---: |
| 1 | Centena de milhar | 100.000 |
| 4 | Dezena de milhar | 40.000 |
| 2 | Unidade de milhar | 2.000 |
| 9 | Centena | 900 |
| 8 | Dezena | 80 |
| 1 | Unidade | 1 |

`1×10⁵ + 4×10⁴ + 2×10³ + 9×10² + 8×10¹ + 1×10⁰`  
`100.000 + 40.000 + 2.000 + 900 + 80 + 1 = 142.981`

Por extenso: cento e quarenta e dois mil novecentos e oitenta e um.

## 3. Quais personagens de As Crônicas de Gelo e Fogo lembram Maquiavel?

**Técnica — Prompt com papel e critérios de evidência.** O papel de analista literário orienta a comparação e a estrutura obriga a associar um evento concreto a cada conceito.

> Faça uma análise comparativa como crítico literário. Use apenas acontecimentos dos livros publicados de *As Crônicas de Gelo e Fogo*. Selecione quatro personagens e, para cada um, associe um episódio concreto a uma ideia de *O Príncipe*. Indique na tabela o livro, o episódio, o conceito e o limite da comparação. Trate inspiração como hipótese interpretativa e só atribua intenção ao autor se houver declaração verificável. Avise sobre spoilers.

**Resposta — spoilers do terceiro livro.** Os paralelos abaixo são leituras comparativas. Para sustentar influência direta, seria necessária evidência sobre o processo criativo de George R. R. Martin.

| Personagem | Episódio de *A Tormenta de Espadas* | Paralelo em *O Príncipe* | Limite da leitura |
| --- | --- | --- | --- |
| Tywin Lannister | Apoia a aliança com os Frey e os Bolton que leva ao Casamento Vermelho e derruba a liderança militar dos Stark. | Cap. XVII. O temor pode ser um instrumento de poder, mas o governante deve evitar o ódio. | A ruptura da hospitalidade alimenta o ressentimento e põe em dúvida o ganho de longo prazo. |
| Petyr Baelish | Organiza a fuga de Sansa após a morte de Joffrey e a apresenta como sua filha bastarda no Vale. | Cap. XVIII. A raposa reconhece armadilhas, e a aparência ajuda a proteger os objetivos do governante. | A manobra amplia o poder pessoal de Petyr. A conservação de um Estado é uma questão distinta. |
| Olenna Tyrell | No relato de Petyr a Sansa, Olenna retira da rede de cabelo da jovem a pedra ligada ao envenenamento de Joffrey. | Cap. XVIII. Dissimulação e reputação permitem agir enquanto se mantém a aparência pública. | A atribuição vem de Petyr, um narrador interessado dentro da história. |
| Daenerys Targaryen | Em Astapor, aparenta aceitar entregar Drogon em troca dos Imaculados e, ao assumir o comando, vira a situação contra os mestres e liberta os soldados. | Cap. XVIII. A combinação da astúcia da raposa com a força do leão. | A libertação dos escravizados tem um propósito moral que também explica a decisão. |

Obras usadas na comparação: George R. R. Martin, *A Tormenta de Espadas* (capítulos de Catelyn, Sansa e Daenerys), e Nicolau Maquiavel, [*O Príncipe*, capítulos XVII e XVIII](https://www.gutenberg.org/ebooks/1232).

## 4. Endpoint para cadastro de Item

**Técnica — Prompt estruturado com contrato e critérios de aceitação.** Exemplos de entradas válidas e inválidas tornam a resposta verificável por testes.

> Atue como desenvolvedor Python. Implemente POST /items com FastAPI e Pydantic v2. O JSON exige nome textual com até 25 caracteres, valor numérico do tipo float e data no formato AAAA-MM-DD igual ou anterior ao dia atual. Retorne HTTP 201 com os três campos validados e um uuid v4 gerado para cada requisição. Use modelos distintos para entrada e saída. Entradas inválidas devem retornar 422. Inclua instruções de execução e testes para a data de hoje, uma data futura, nome com 25 e 26 caracteres, tipos inválidos e dois UUIDs distintos para o mesmo payload.

**Resposta.** A implementação está em [main.py](main.py) e os testes em [tests/test_items.py](tests/test_items.py). A data atual é avaliada a cada requisição pelo calendário local do servidor. O UUID é gerado em memória a cada POST.

### Executar

Na raiz do projeto, com Python 3.10 ou superior:

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Abra a [documentação interativa](http://127.0.0.1:8000/docs) ou execute:

```bash
curl -i http://127.0.0.1:8000/items \
  -H 'Content-Type: application/json' \
  -d '{"nome":"Caderno","valor":19.9,"data":"2024-01-15"}'
```

O retorno HTTP 201 contém `nome`, `valor`, `data` e `uuid`. Falhas de validação geram HTTP 422 com detalhes.

### Testar

```bash
python -m unittest discover -s tests -v
```
