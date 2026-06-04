import random
import discord
from discord.ext import commands
import aiohttp

# Configuração das permissões (Intents)
intents = discord.Intents.default()
intents.message_content = True  # Permite ler as mensagens para o "!" funcionar

# Criando o bot com o prefixo "!"
bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

@bot.event
async def on_ready():
    # Define o status "Jogando..."
    status_do_bot = discord.Game(name="!ajuda")
    await bot.change_presence(activity=status_do_bot)
    
    print(f"🤖 Bot online com sucesso como: {bot.user.name}")
    print("----------------------------------------")

# 🎲 COMANDO !DADO
@bot.command(name="dado")
async def dado(ctx, lados: int = 6):
    """Rola un dado virtual (Exemplo: !dado 20)"""
    if lados <= 1:
        embed = discord.Embed(
            description="⚠️ O dado precisa ter pelo menos 2 lados!",
            color=0xE02B2B,
        )
        await ctx.send(embed=embed)
        return

    resultado = random.randint(1, lados)
    
    embed = discord.Embed(
        title="🎲 Dado Rolado!",
        description=f"**{ctx.author.name}** rolou um dado de **{lados} lados** e tirou: **{resultado}**!",
        color=0xBEBEFE,
    )
    await ctx.send(embed=embed)


# 🖼️ COMANDO !MEME
@bot.command(name="meme")
async def meme(ctx):
    """Puxa um meme aleatório da internet"""
    try:
        # Avisa que o bot está "digitando" enquanto busca o meme na web
        await ctx.typing()

        async with aiohttp.ClientSession() as session:
            async with session.get("https://meme-api.com/gimme/wholesomememes") as response:
                if response.status == 200:
                    data = await response.json()

                    embed = discord.Embed(
                        title=data.get("title", "Meme Aleatório"),
                        url=data.get("postLink"),
                        color=0xBEBEFE,
                    )
                    embed.set_image(url=data.get("url"))
                    embed.set_footer(
                        text=f"Subreddit: r/{data.get('subreddit')} | 👍 {data.get('ups')}"
                    )
                    
                    await ctx.send(embed=embed)
                else:
                    embed = discord.Embed(
                        description="❌ Não consegui carregar um meme agora. Tente novamente!",
                        color=0xE02B2B,
                    )
                    await ctx.send(embed=embed)
                    
    except Exception as e:
        print(f"Erro ao buscar meme: {e}")
        embed = discord.Embed(
            description="❌ Ocorreu um erro ao tentar buscar o meme.",
            color=0xE02B2B,
        )
        await ctx.send(embed=embed)

        # 🇧🇷 COMANDO !MEMEBR
@bot.command(name="memebr")
async def memebr(ctx):
    """Puxa um meme brasileiro aleatório do Reddit"""
    try:
        # Avisa no chat que o bot está procurando o meme
        await ctx.typing()

        # Escolhe aleatoriamente entre os melhores subreddits de memes brasileiros
        subreddits = ["eu_nvr", "O_PACOTE", "SemContexto"]
        sub_escolhido = random.choice(subreddits)

        async with aiohttp.ClientSession() as session:
            # Puxa um meme aleatório do subreddit brasileiro escolhido
            async with session.get(f"https://meme-api.com/gimme/{sub_escolhido}") as response:
                if response.status == 200:
                    data = await response.json()

                    # Monta o visual do meme no Discord
                    embed = discord.Embed(
                        title=data.get("title", "Meme Brasileiro! 😂"),
                        url=data.get("postLink"),
                        color=0x2ECC71,  # Cor verde para combinar com o Brasil
                    )
                    embed.set_image(url=data.get("url"))
                    embed.set_footer(
                        text=f"Vindo do r/{data.get('subreddit')} | 👍 {data.get('ups')} curtidas"
                    )
                    
                    await ctx.send(embed=embed)
                else:
                    embed = discord.Embed(
                        description="❌ Não consegui conectar à fábrica de memes agora. Tente de novo!",
                        color=0xE02B2B,
                    )
                    await ctx.send(embed=embed)
                    
    except Exception as e:
        print(f"Erro ao buscar meme BR: {e}")
        embed = discord.Embed(
            description="❌ Ocorreu um erro ao tentar buscar o meme brasileiro.",
            color=0xE02B2B,
        )
        await ctx.send(embed=embed)

        # 🔮 COMANDO !8BALL
@bot.command(name="8ball")
async def eight_ball(ctx, *, pergunta: str):
    """Responde a uma pergunta sobre o futuro (Exemplo: !8ball eu vou passar na prova?)"""
    respostas = [
        "Sim, com certeza! 🌟",
        "Não conte com isso. ❌",
        "Minhas fontes dizem que sim. 👀",
        "Pergunte novamente mais tarde... 💤",
        "Sinais apontam que não. 📉",
        "Completamente provável! 👍",
        "Melhor eu não te contar agora... 🤫",
        "Sem dúvidas! 🔥"
    ]
    
    resposta_escolhida = random.choice(respostas)
    
    embed = discord.Embed(
        title="🔮 A Bola 8 Mágica Falou:",
        color=0x9B59B6 # Roxo místico
    )
    embed.add_field(name="❓ Pergunta:", value=pergunta, inline=False)
    embed.add_field(name="✨ Resposta:", value=resposta_escolhida, inline=False)
    
    await ctx.send(embed=embed)

    # ⚔️ COMANDO !PPT
@bot.command(name="ppt")
async def ppt(ctx, escolha_usuario: str):
    """Jogue Pedra, Papel ou Tesoura contra o bot (Exemplo: !ppt pedra)"""
    escolha_usuario = escolha_usuario.lower()
    opcoes = ["pedra", "papel", "tesoura"]
    
    if escolha_usuario not in opcoes:
        await ctx.send("⚠️ Escolha inválida! Digite apenas: `!ppt pedra`, `!ppt papel` ou `!ppt tesoura`.")
        return
        
    escolha_bot = random.choice(opcoes)
    resultado = ""
    
    if escolha_usuario == escolha_bot:
        resultado = "Empate! 🤝"
    elif (escolha_usuario == "pedra" and escolha_bot == "tesoura") or \
         (escolha_usuario == "papel" and escolha_bot == "pedra") or \
         (escolha_usuario == "tesoura" and escolha_bot == "papel"):
        resultado = f"Você ganhou! 🎉"
    else:
        resultado = f"Eu ganhei! 🤖"
        
    embed = discord.Embed(
        title="🪨 📄 ✂️ Pedra, Papel ou Tesoura",
        description=f"Você escolheu: **{escolha_usuario.capitalize()}**\nEu escolhi: **{escolha_bot.capitalize()}**\n\n**{resultado}**",
        color=0x34495E
    )
    await ctx.send(embed=embed)

    # 👤 COMANDO !AVATAR
@bot.command(name="avatar")
async def avatar(ctx, membro: discord.Member = None):
    """Mostra a foto de perfil de alguém (Exemplo: !avatar @usuario)"""
    # Se o usuário não marcar ninguém, mostra o avatar dele mesmo
    membro = membro or ctx.author
    
    embed = discord.Embed(
        title=f"🖼️ Avatar de {membro.name}",
        color=0xBEBEFE
    )
    embed.set_image(url=membro.display_avatar.url)
    
    await ctx.send(embed=embed)

    # 🧹 COMANDO !LIMPAR
@bot.command(name="limpar")
@commands.has_permissions(manage_messages=True) # Só quem tem permissão de gerenciar mensagens pode usar
async def limpar(ctx, quantidade: int):
    """Apaga mensagens antigas do chat (Exemplo: !limpar 10)"""
    if quantidade <= 0:
        await ctx.send("⚠️ Digite um número maior que 0!")
        return
        
    # Deleta as mensagens + a mensagem do próprio comando
    deletadas = await ctx.channel.purge(limit=quantidade + 1)
    
    # Envia uma mensagem avisando que limpou e deleta ela depois de 3 segundos
    msg_aviso = await ctx.send(f"🧹 Chat limpo! Foram apagadas **{len(deletadas) - 1}** mensagens.")
    await msg_aviso.delete(delay=3)

    # 📜 COMANDO !AJUDA
@bot.command(name="ajuda")
async def ajuda(ctx):
    """Mostra a lista de comandos do bot e como usá-los"""
    embed = discord.Embed(
        title="🤖 Painel de Ajuda do Bot do Kamu",
        description="Aqui estão todos os comandos disponíveis no servidor! Use o prefixo `!` antes de cada um.",
        color=0xBEBEFE
    )
    
    # Adicionando os comandos de Diversão/Memes
    embed.add_field(
        name="🎮 Diversão & Entretenimento",
        value=(
            "`!dado [lados]` - Rola um dado. Ex: `!dado 20` (Padrão: 6)\n"
            "`!meme` - Puxa um meme gringo aleatório.\n"
            "`!memebr` - Puxa um meme 100% brasileiro (PT-BR).\n"
            "`!8ball [pergunta]` - Faça uma pergunta para a Bola 8 Mágica.\n"
            "`!ppt [pedra/papel/tesoura]` - Jogue contra o bot.\n"
            "`!coinflip` - Jogue uma moeda no ar.\n"
            "`!calcular [n1] [op] [n2]` - Faz contas básicas.\n"
            "`!abraco [@usuario]` - Dá um abraço virtual em um amigo.\n"
            "`!avatar [@usuario]` - Mostra a foto de perfil ampliada de alguém.\n"
        ),
        inline=False
    )
    
    # Adicionando os comandos de Utilidade/Moderação
    embed.add_field(
        name="🛠️ Utilidade & Moderação",
        value=(
            "`!limpar [quantidade]` - Apaga mensagens do chat.\n"
            "`!enquete [pergunta]` - Cria uma votação com ✅ e ❌.\n"
        ),
        inline=False
    )
    
    # Rodapé bonitinho
    embed.set_footer(
        text=f"Solicitado por {ctx.author.name}",
        icon_url=ctx.author.display_avatar.url
    )
    
    await ctx.send(embed=embed)

    # 🪙 COMANDO !CARAOUCOROA
@bot.command(name="caraoucoroa", aliases=["coinflip"])
async def cara_ou_coroa(ctx):
    """Gira uma moeda virtual (Cara ou Coroa)"""
    lado = random.choice(["Cara 👤", "Coroa 👑"])
    
    embed = discord.Embed(
        title="🪙 A moeda girou no ar...",
        description=f"E o resultado foi: **{lado}**!",
        color=0xF1C40F # Cor dourada de moeda
    )
    await ctx.send(embed=embed)

# 📊 COMANDO !ENQUETE (APENAS COM PERMISSÃO)
@bot.command(name="enquete")
@commands.has_permissions(manage_channels=True) # 🔒 Só quem gerencia canais pode usar
async def enquete(ctx, *, pergunta: str):
    """Cria uma votação rápida no chat (Apenas para Moderadores)"""
    embed = discord.Embed(
        title="📊 Nova Enquete!",
        description=pergunta,
        color=0x3498DB
    )
    embed.set_footer(text=f"Enquete criada por: {ctx.author.name} | Vote abaixo!")
    
    # Envia a mensagem da enquete e adiciona as reações
    mensagem = await ctx.send(embed=embed)
    await mensagem.add_reaction("✅")
    await mensagem.add_reaction("❌")

# 🚨 TRATAMENTO DE ERRO (Caso alguém sem permissão tente usar)
@enquete.error
async def enquete_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        embed = discord.Embed(
            description="❌ Você não tem permissão (`Gerenciar Canais`) para usar este comando!",
            color=0xE02B2B
        )
        await ctx.send(embed=embed)
    # 🧮 COMANDO !CALCULAR
@bot.command(name="calcular", aliases=["calc"])
async def calcular(ctx, num1: float, operacao: str, num2: float):
    """Faz contas de matemática básicas (Exemplo: !calcular 5 + 5 ou 10 * 2)"""
    resultado = 0
    
    if operacao == "+":
        resultado = num1 + num2
    elif operacao == "-":
        resultado = num1 - num2
    elif operacao in ["*", "x"]:
        resultado = num1 * num2
    elif operacao == "/":
        if num2 == 0:
            await ctx.send("⚠️ Erro: Não dá para dividir por zero!")
            return
        resultado = num1 / num2
    else:
        await ctx.send("⚠️ Operação inválida! Use: `+`, `-`, `*` ou `/`.")
        return

    embed = discord.Embed(
        title="🧮 Calculadora",
        description=f"Conta: `{num1} {operacao} {num2}`\nResultado: **{resultado}**",
        color=0x2ECC71
    )
    await ctx.send(embed=embed)

    # 👥 COMANDO !ABRACO
@bot.command(name="abraco")
async def abraco(ctx, membro: discord.Member):
    """Dá um abraço virtual em alguém (Exemplo: !abraco @usuario)"""
    if membro == ctx.author:
        await ctx.send("Você não pode abraçar a si mesmo... mas tome um abraço meu! 🤗")
        return

    # Lista de GIFs fofos de abraço da internet
    gifs_abraco = [
        "https://i.giphy.com/media/v1.Y2lkPTc5MGI3NjExM3Y0Z3R6MXRjdXN6MXRjdXN6MXRjdXN6MXRjdXN6MXRjdXN6bCZjdD1n/od5H3PmEG5EVq/giphy.gif",
        "https://i.giphy.com/media/v1.Y2lkPTc5MGI3NjExM3Y0Z3R6MXRjdXN6MXRjdXN6MXRjdXN6MXRjdXN6MXRjdXN6bCZjdD1n/wnHBmeF7C9vOw/giphy.gif",
        "https://i.giphy.com/media/v1.Y2lkPTc5MGI3NjExM3Y0Z3R6MXRjdXN6MXRjdXN6MXRjdXN6MXRjdXN6MXRjdXN6bCZjdD1n/u9Bxkne65801O/giphy.gif"
    ]
    
    embed = discord.Embed(
        description=f"💖 **{ctx.author.name}** deu um grande abraço em **{membro.name}**!",
        color=0xE91E63 # Rosa fofo
    )
    embed.set_image(url=random.choice(gifs_abraco))
    
    await ctx.send(embed=embed)


# 🔑 COLOQUE SEU TOKEN AQUI DENTRO DAS ASPAS:
bot.run("MTUxMDEyMDkwNjU5MTA0MzY5NA.G-cn8V.j_lkmPAZtkXR1VOabh0OD8BjqvOTcOtEoBbjIQ")