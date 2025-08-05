import math
import matplotlib.pyplot as plt

# Supondo:
# - 160 palavras por minuto em média em uma conversa normal
# - 1 palavra ≈ 6 tokens (em inglês, isso varia entre 4-6 tokens, aqui usamos 6 como média para safety)

def estimate_tokens_per_hour(wpm=160, tokens_per_word=6, minutes=60):
    words = wpm * minutes
    tokens = words * tokens_per_word
    return tokens

# Preços (GPT-4o)
price_per_1k_input = 0.005
price_per_1k_output = 0.015

# Estimar tokens
input_tokens = estimate_tokens_per_hour()
output_tokens = int(input_tokens * 0.6)  # saída geralmente menor que entrada

# Custo estimado
input_cost = input_tokens / 1000 * price_per_1k_input
output_cost = output_tokens / 1000 * price_per_1k_output
total_cost = input_cost + output_cost

# Visualização
labels = ['Input (transcrição)', 'Output (tradução)', 'Total']
costs = [input_cost, output_cost, total_cost]

plt.bar(labels, costs)
plt.ylabel("Custo (USD)")
plt.title("Custo estimado GPT-4o por hora de conversa")
plt.grid(True)
plt.tight_layout()
plt.show()

# Retornar valores brutos também
(input_tokens, output_tokens, input_cost, output_cost, total_cost)