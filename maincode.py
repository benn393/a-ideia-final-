import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.command(name="ola")
async def ola(ctx):
    await ctx.send("bom dia povo bom, vc gostaria de começar meu jogo?(s para sim , n para não)")
    ns = await bot.wait_for("message", check=lambda message: message.author == ctx.author and message.content.lower() in ["s", "n"])




    texto = ns.content.lower().strip()

    if texto == "n":
        await ctx.send("certo voce pode escrever >!ola< novamente se mudar de ideia")

    if texto == "s":
            await ctx.send("certo, vamos começar com seu nome, qual seria ele?")
            name = await bot.wait_for("message", check=lambda message: message.author == ctx.author)

            print(name.content)



            await ctx.send("escolha sua classe 1-magico, 2-recruta 3-larápio")
            classe = await bot.wait_for("message", check=lambda message: message.author == ctx.author and message.content.lower() in ["1", "2", "3"])

            if classe.content == "1":
                print("magico")
            if classe.content == "2":
                print("recruta")
            if classe.content == "3":
                print("larápio")




            await ctx.send("agora nos vamos começar de verdade. Use, stats para checkar seus status a qualquer momento, e, start agora para começar.")
            start = await bot.wait_for("message", check=lambda message: message.author == ctx.author and message.content.lower() in ["start", "stats"])


            if start.content == "stats":
                await ctx.send(f"nome:{name.content}")
                await ctx.send(f"classe:{classe.content}")
                await ctx.send("agora podemos começar usando, start")

                start = await bot.wait_for("message", check=lambda message: message.author == ctx.author and message.content.lower() in ["start", "stats"])
            if start.content == "start":
                if classe.content == "1":
                    await ctx.send("você acorda dentro de uma tenda de circo, e escuta um grande estrondo fora do seu quarto, você se levanta e vai checar...")
                elif classe.content == "2":
                    await ctx.send("você acorda dentro de uma casa de classe baixa, e escuta um grande estrondo fora do seu quarto, você se levanta e vai checar...")
                elif classe.content == "3":
                    await ctx.send("você acorda em uma cabana abandona , e escuta um grande estrondo fora do seu quarto, você se levanta e vai checar...")

            await ctx.send("...🚶‍♂️‍➡️")
            await ctx.send("você chega na cozinha e vê uma sombra dentroda cozinha roubando suas coisas")

  #codigo ainda sendo escrito.(algumas coisas podem mudar)

dowload do bot.(https://discord.com/oauth2/authorize?client_id=1570172072867537077&permissions=2048&integration_type=0&scope=bot)
