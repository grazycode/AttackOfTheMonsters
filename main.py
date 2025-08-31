from code.game import Game

# Show instructions in terminal
print("================= INSTRUÇÕES DO JOGO RU: 4701446 ==================")
print("- Use as setas ↑ ↓ ← → para mover o personagem")
print("- Aperte ESPAÇO para atirar")
print("- Mata os monstros para ganhar pontos")
print("- Pressione M para voltar ao menu nas telas de High Score e Credit")
print("- Objetivo: matar os monstros e passar de nível")
print("==================================================================")

# Start the game
game = Game()
game.run()