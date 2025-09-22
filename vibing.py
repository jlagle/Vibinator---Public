import discord
#from discord import app_commands
from discord.ext import commands
from datetime import datetime
from datetime import date
from datetime import *
from time import sleep
from random import randint, choice
#from seltzerwater import weeklyfree
import requests
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.options import Options
import pandas as pd

client = commands.Bot(command_prefix='.',intents=discord.Intents.all())
client.remove_command('help')

def timew():
    today = datetime.today()
    todayTime = today.time()
    todayHour = int(todayTime.hour) - 3
    if int(todayHour) == -1:
        todayHour = 11
    if int(todayHour) == -2:
        todayHour = 10
    if int(todayHour) == -3:
        todayHour = 9
    todayMinutes = str(todayTime.minute)
    if len(todayMinutes) < 2:
        todayMinutes = '0' + str(todayMinutes)
    if todayHour > 12:
        todayHour = todayHour - 12
        timed = 'Time (PST): ' + ' ' + str(todayHour) + ':' + str(todayMinutes) + ' ' + 'PM'
    else:
        timed = 'Time (PST): ' + ' ' + str(todayHour) + ':' + str(todayMinutes) + ' ' + 'AM'
    return timed

def timee():
    today = datetime.today()
    todaytime = today.time()
    todaytimeformated = 'Time (EST):  ' + todaytime.strftime('%I:%M %p')
    return todaytimeformated

@client.event
async def on_ready():
    print('Bot On!')
    await client.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name='My Vibes Increase'))

@client.command(name="purge")
@commands.has_permissions(administrator=True)
async def purge(ctx, amount=1):
    print('purging!')
    await ctx.channel.purge(limit=amount+1)

@client.command()
async def cocknball(ctx,message):
    data = pd.DataFrame(columns=['content', 'time', 'author'])
    limit = 1000
    async for ctx in ctx.channel.history(limit=limit):  # As an example, I've set the limit to 10000
        if ctx.author != client.user:
            data = data.append({'content': ctx,
                                'time': ctx.created_at,
                                'author': ctx.author}, ignore_index=True)
            if len(data) == limit:
                break
    file_location = "data.csv"  # Set the string to where you want the file to be saved to
    data.to_csv(file_location)
    sendToChannel = client.get_channel(980338430389129256)
    await sendToChannel.send('what you said: ' + message)

@client.command()
async def dothing(ctx):
    starting = pd.DataFrame(columns=['Username','Chips','Year','Month','Day','Hour','Minute','Second'])
    #starting = pd.read_csv('savingNums.csv')
    #starting = starting.drop(starting.columns[[0]],axis=1)
    starting = starting.append({'Username': 'a' + str(ctx.author.id), 'Chips': 4000, 'Year':datetime.today().year, 'Month':datetime.today().month, 'Day':datetime.today().day,
                                'Hour':datetime.today().hour, 'Minute':datetime.today().minute, 'Second':datetime.today().second},ignore_index=True)
    starting.to_csv('savingNums.csv')

    await ctx.send('Done')

@client.command()
async def bread(ctx):
    activeUser = 'a' + str(ctx.author.id)
    sheet = pd.read_csv('savingNums.csv')
    counter = 0
    for i in sheet['Username'].values:
        counter += 1
        if i == activeUser:
            #if sheet['Time'].values[counter-1] < datetime.today().strftime('%Y-%m-%d %H:%M:%S'):
            break
        else:
            if counter == len(sheet['Username'].values):
                await ctx.send(
                    'Looks like you haven\'t played with us before; I\'ll add you and give you 1000 chips to start with!')
                starting = sheet.drop(sheet.columns[[0]], axis=1)
                # starting = starting.append(
                #    {'Username': 'a' + str(ctx.author.id), 'Chips': 1000, 'Time': datetime.now().strftime("%H:%M:%S"),
                #     'Date': date.today()}, ignore_index=True)
                starting = starting.append(
                    {'Username': 'a' + str(ctx.author.id), 'Chips': 1000, 'Time': datetime.now().strftime("%H:%M:%S"),
                     'Date': date.today()}, ignore_index=True)
                starting.to_csv('savingNums.csv')
            pass
    await ctx.send('Done')

@client.command()
async def inc(ctx,choose,amount):
    if ctx.author.id == 257593251601580034:
        activeUser = 'a' + str(ctx.author.id)
        starting = pd.read_csv('savingNums.csv')
        sheet = starting.drop(starting.columns[[0]],axis=1)
        counter = 0
        amount = int(amount)
        pDay = int(sheet['Day'].values[counter - 1])
        pHour = int(sheet['Hour'].values[counter - 1])
        pMinute = int(sheet['Minute'].values[counter - 1])
        pSecond = int(sheet['Second'].values[counter - 1])
        if choose == 'now' and amount == 0:
            await ctx.send('Current Times: \nDay: ' + str(pDay) + '\nHour: ' + str(pHour) + '\nMinute: ' + str(pMinute) + '\nSecond: ' + str(pSecond))
        elif choose == 'sub':
            for i in sheet['Username'].values:
                counter += 1
                if i == activeUser:
                    sheet.loc[counter-1,'Day'] = pDay - amount
                else:
                    pass
            sheet.to_csv('savingNums.csv')
        else:
            for i in sheet['Username'].values:
                counter += 1
                if i == activeUser:
                    if choose.lower() == 'day':
                        sheet.loc[counter-1,'Day'] = pDay + amount
                    elif choose.lower() == 'hour':
                        sheet.loc[counter - 1, 'Hour'] = pHour + amount
                    elif choose.lower() == 'minute':
                        sheet.loc[counter - 1, 'Minute'] = pMinute + amount
                    elif choose.lower() == 'second':
                        sheet.loc[counter - 1, 'Second'] = pSecond + amount
                else:
                    pass
            sheet.to_csv('savingNums.csv')
            #await ctx.send('New time entry: \nDay: ' + str(pDay) + '-->' + str(sheet['Day'].values[counter - 1]) + '\nHour: ' + str(pHour) + '-->' + str(sheet['Hour'].values[counter - 1]) + '\nMinute: '
            #                + str(pMinute) + '-->' + str(sheet['Minute'].values[counter - 1]) + '\nSecond: ' + str(pSecond) + '-->' + str(sheet['Second'].values[counter - 1]))
        await ctx.send('Done')
    else:
        pass

@client.command()
async def pingtest(ctx, user = None):
    if user == None:
        await ctx.send('No one')
    else:
        activeUser = user.split("<")[1]
        activeUser = activeUser.split(">")[0]
        activeUser = activeUser.split("@")[1]
        print(f"<@{activeUser}> black people")

playerTotal = 0
bankerTotal = 0
@client.command()
async def baccarat(ctx,place,bet):
    yesPlace = ['banker', 'player', 'tie']
    activeUser = 'a' + str(ctx.author.id)
    sheet = pd.read_csv('savingNums.csv')
    counter = 0
    bet = int(bet)

    for i in sheet['Username'].values:
        counter += 1
        if i == activeUser:
            userChips = int(sheet['Chips'].values[counter - 1])

    if place.lower() not in yesPlace:
        await ctx.send('Invalid bet placement')
    elif userChips < bet:
        await ctx.send('Not enough chips!')
    else:
        deck = {'hearts': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
                'clubs': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
                'spaids': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13],
                'diamonds': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]}
        players = {'banker': [], 'player': []}


        def drawCard(active):
            suit = list(deck.keys())[randint(0, 3)]
            value = deck[suit][randint(0, 12)]
            card = str(suit[0]) + str(value)
            global bankerTotal
            global playerTotal

            if value >= 10:
                value = 0

            if active == 'banker':
                bankerTotal += value
            else:
                playerTotal += value

            return card

        def MakeHand():
            players['banker'].append(drawCard('banker'))
            players['banker'].append(drawCard('banker'))
            players['player'].append(drawCard('player'))
            players['player'].append(drawCard('player'))
            return players

        MakeHand()
        await ctx.send(str(players))
        await ctx.send('Player total: ' + str(playerTotal))
        await ctx.send('Banker total: ' + str(bankerTotal))

    await ctx.send('Done')

@client.command()
async def chips(ctx, user=None):
    sheet = pd.read_csv('savingNums.csv')
    counter = 0
    if user == None:
        activeUser = 'a' + str(ctx.author.id)
        for i in sheet['Username'].values:
            counter += 1
            if i == activeUser:
                await ctx.send('Your chip balance: ' + str(sheet['Chips'].values[counter-1]))
                break
            else:
                if counter == len(sheet['Username'].values):
                    await ctx.send('Looks like you haven\'t played with us before; I\'ll save your info and give you 1000 chips to start with!')
                    starting = sheet.drop(sheet.columns[[0]], axis=1)
                    starting = starting.append({'Username': 'a' + str(ctx.author.id), 'Chips': 1000, 'Year': datetime.today().year, 'Month': datetime.today().month, 'Day': datetime.today().day,
                                                'Hour': datetime.today().hour, 'Minute': datetime.today().minute, 'Second': datetime.today().second}, ignore_index=True)
                    starting.to_csv('savingNums.csv')
                pass
    else:
        activeUser = user.split("<")[1]
        activeUser = activeUser.split(">")[0]
        activeUser = activeUser.split("@")[1]
        activeUser = 'a' + str(activeUser)
        for i in sheet['Username'].values:
            counter += 1
            if i == activeUser:
                activeUser = activeUser.split("a")[1]
                await ctx.send(f"<@{activeUser}>" + '\'s chip balance: ' + str(sheet['Chips'].values[counter-1]))
                break
            else:
                if counter == len(sheet['Username'].values):
                    activeUser = activeUser.split("a")[1]
                    await ctx.send('Looks like ' + f"<@{activeUser}>" + ' hasn\'t played before!')
                pass

@client.command()
async def cointoss(ctx, face, bet):
    activeUser = 'a' + str(ctx.author.id)
    sheet = pd.read_csv('savingNums.csv')
    sheet = sheet.drop(sheet.columns[[0]], axis=1)
    counter = 0
    bet = int(bet)
    toss = randint(1,2)
    for i in sheet['Username'].values:
        counter += 1
        if i == activeUser:
            if int(sheet['Chips'].values[counter-1]) >= bet:
                if toss == 1:
                    toss = 'heads'
                else:
                    toss = 'tails'
                if face == toss:
                    counter = 0
                    for o in sheet['Username'].values:
                        counter += 1
                        if o == activeUser:
                            pChip = int(sheet['Chips'].values[counter-1])
                            pChip = pChip + bet
                            sheet.loc[counter-1,"Chips"] = pChip
                            sheet.to_csv('savingNums.csv')
                    await ctx.send('You win! +' + str(int(bet)) + ' chips')
                else:
                    counter = 0
                    for o in sheet['Username'].values:
                        counter += 1
                        if o == activeUser:
                            pChip = int(sheet['Chips'].values[counter - 1])
                            pChip = pChip - bet
                            sheet.loc[counter - 1, "Chips"] = pChip
                            sheet.to_csv('savingNums.csv')
                    await ctx.send('Not so lucky... -' + str(int(bet)) + ' chips')
                break
            else:
                await ctx.send("Not enough chips to bet, you need " + str(bet - int(sheet['Chips'].values[counter-1])) + ' more :(')
                break
        else:
            if counter == len(sheet['Username'].values):
                await ctx.send('It doesn\'t look like you\'ve played with us before. Try .chips to get started!')

@client.command()
async def daily(ctx):
    activeUser = 'a' + str(ctx.author.id)
    sheet = pd.read_csv('savingNums.csv')
    counter = 0
    for i in sheet['Username'].values:
        counter += 1
        if i == activeUser:
            pYear = int(sheet['Year'].values[counter-1])
            pMonth = int(sheet['Month'].values[counter - 1])
            pDay = int(sheet['Day'].values[counter-1])
            pHour = int(sheet['Hour'].values[counter-1])
            pMinute = int(sheet['Minute'].values[counter-1])
            pSecond = int(sheet['Second'].values[counter-1])
            startDate = datetime(pYear, pMonth, pDay, pHour, pMinute, pSecond)
            nowDate = datetime.today()
            if startDate + timedelta(days=1) < nowDate:
                starting = pd.read_csv('savingNums.csv')
                sheet = starting.drop(starting.columns[[0]], axis=1)
                chipsOP = int(sheet['Chips'].values[counter-1])
                sheet.loc[counter - 1, 'Year'] = datetime.today().year
                sheet.loc[counter - 1, 'Month'] = datetime.today().month
                sheet.loc[counter - 1, 'Day'] = datetime.today().day
                sheet.loc[counter - 1, 'Hour'] = datetime.today().hour
                sheet.loc[counter - 1, 'Minute'] = datetime.today().minute
                sheet.loc[counter - 1, 'Second'] = datetime.today().second
                sheet.loc[counter - 1,'Chips'] = chipsOP + 250
                sheet.to_csv('savingNums.csv')
                await ctx.send('You\'ve claimed your daily **250** chips! Come back in **24** hours to claim more!')
            else:
                difDay = str(startDate + timedelta(days=1) - nowDate)
                difDayHr = difDay.split(':')[0]
                difDayMin = difDay.split(':')[1]
                if difDayMin == '00':
                    difDayMin = difDayMin[0]
                elif difDayMin.startswith('0'):
                    difDayMin = difDayMin.split('0')[1]
                difDaySec = difDay.split(':')[2]
                difDaySec = difDaySec.split('.')[0]
                if difDaySec == '00':
                    difDaySec = difDaySec[0]
                elif difDaySec.startswith('0'):
                    difDaySec = difDaySec.split('0')[1]
                if difDayHr != '0':
                    #removed for simplicity
            break
        else:
            if counter == len(sheet['Username'].values):
                await ctx.send('User not found: try using .chips!')

@client.command()
async def texta(ctx,*,stats):
    count = 0
    for i in range(0, len(stats)):
        if stats[i] == ' ':
            count += 1
    await ctx.send(count)


# key 3xbPqYMzLkHpKf94caUH
# link https://api.mozambiquehe.re/bridge?version=5&platform=PC&player=juneyspy&auth=3xbPqYMzLkHpKf94caUH
@client.command()
async def apex(ctx, user, plat):
    plat = plat.upper()
    plats = ['X1','PS4','PC']
    if plat in plats:
        #gets api link for username and platform input and makes it a var
        link = 'https://api.mozambiquehe.re/bridge?version=5&platform=' + plat + '&player=' + user + '&auth=3xbPqYMzLkHpKf94caUH'
        r = requests.get(link, auth=('user','pass'))
        all_stats = r.text
        #if api cant connect it sends back a response
        if all_stats == '{"Error":"Unable to contact our Origin auth sub-server."}':
            await ctx.send('Uh oh! Looks like we can\'t reach the Apex servers right now. Try this command later!')
        elif all_stats == '{"Error":"All services are currently down for scheduled maintenance."}':
            await ctx.send('Uh oh! Looks like the servers are down for maintenance. Try this command again later.')
        elif all_stats == '{"Error":"Player ' + user + ' not found (code 102 - from origin backup api)"}':
            await ctx.send('Unknown player name. Make sure you\'re using your **Origin** username!')
        else:
            try:
                BR_ranked = all_stats.split('"rank"')[1]
            except:
                await ctx.send('An unaccounted-for error has come up!\n' +\
                               'Raw text: ' + all_stats)
        #splits text into chunks (page -> br rank and after -> br rank -> rank name & division
        BR_ranked = all_stats.split('"rank"')[1]
        BR_ranked = BR_ranked.split('"arena"')[0]
        BR_rank = BR_ranked.split('rankName": "')[1]
        BR_rank = BR_rank.split('"')[0]
        BR_rankdiv = BR_ranked.split('rankDiv": ')[1]
        BR_rankdiv = BR_rankdiv.split(',')[0]
        #if unranked, removes division
        if BR_rank == 'Unranked':
            BR_rankdiv = ''
        else:
            pass
        #if masters or pred it shows rank number instead of division
        if BR_rank == 'Master':
            BR_pos = BR_ranked.split('PosPlatform": ')[1]
            BR_pos = BR_pos.split(',')[0]
            BR_rankdiv = '#' + BR_pos
        elif BR_rank == 'Apex Predator':
            BR_pos = BR_ranked.split('PosPlatform": ')[1]
            BR_pos = BR_pos.split(',')[0]
            BR_rankdiv = '#' + BR_pos
        else:
            pass
        #splits text into chunks (page -> arena rank and after -> arena rank -> rank name & division
        ARENA_ranked = all_stats.split('"arena"')[1]
        ARENA_ranked = ARENA_ranked.split('"battlepass"')[0]
        ARENA_rank = ARENA_ranked.split('Name": "')[1]
        ARENA_rank = ARENA_rank.split('"')[0]
        ARENA_rankdiv = ARENA_ranked.split('rankDiv": ')[1]
        ARENA_rankdiv = ARENA_rankdiv.split(',')[0]
        #if unranked, removes division
        if ARENA_rank == 'Unranked':
            ARENA_rankdiv = ''
        else:
            pass
        #if masters or pred, changes division to placement
        if ARENA_rank == 'Master':
            ARENA_pos = ARENA_ranked.split('PosPlatform": ')[1]
            ARENA_pos = ARENA_pos.split(',')[0]
            if ARENA_pos == '-1':
                ARENA_rankdiv = ''
            else:
                ARENA_rankdiv = '#' + ARENA_pos
        elif ARENA_rank == 'Apex Predator':
            ARENA_pos = ARENA_ranked.split('PosPlatform": ')[1]
            ARENA_pos = ARENA_pos.split(',')[0]
            ARENA_rankdiv = '#' + ARENA_pos
        else:
            pass
        #gets active legend and makes link
        LEGEND_recent = all_stats.split('LegendName": "')[1]
        LEGEND_recent = LEGEND_recent.split('"')[0]
        LEGEND_img = 'https://api.mozambiquehe.re//assets//icons//'+LEGEND_recent.lower()+'.png'
        #gets currect activity
        USER_info = all_stats.split('realtime')[1]
        USER_info = USER_info.split('"legends"')[0]
        USER_info = USER_info.split('isOnline": ')[1]
        USER_online = USER_info.split(',')[0]
        #1 = online   2 = offline   sets var to readable word and gets green/red circle for footer
        if USER_online == '1':
            USER_online = 'Online'
            USER_onlineimg = 'https://upload.wikimedia.org/wikipedia/commons/thumb/0/0e/Ski_trail_rating_symbol-green_circle.svg/1200px-Ski_trail_rating_symbol-green_circle.svg.png'
        else:
            USER_online = 'Offline'
            USER_onlineimg = 'https://upload.wikimedia.org/wikipedia/commons/thumb/0/02/Red_Circle%28small%29.svg/2048px-Red_Circle%28small%29.svg.png'
        #gets players' global username
        USER_name = all_stats.split('name": "')[1]
        USER_name = USER_name.split('"')[0]
        #get user's level
        USER_level = all_stats.split('level": ')[1]
        USER_level = USER_level.split(',')[0]
        #rank to emoji dictionary
        EMOJI_ranked = {'Bronze':'<:Ranked_Bronze:959996458038329364>', 'Silver':'<:Ranked_Silver:959996492049969152>',
                        'Gold':'<:Ranked_Gold:959996513642233856>','Platinum':'<:Ranked_Platinum:959996520210509875>',
                        'Diamond':'<:Ranked_Diamond:959996528058056815>','Master':'<:Ranked_Master:959996536056586290>',
                        'Apex Predator':'<:Ranked_Apex_Predator:959996543270797352>','Unranked':'<:Ranked_Bronze:959996458038329364>'}
        #\<:Ranked_Bronze:959996458038329364>
        #\<:Ranked_Silver:959996492049969152>
        #\<:Ranked_Gold:959996513642233856>
        #\<:Ranked_Platinum:959996520210509875>
        #\<:Ranked_Diamond:959996528058056815>
        #\<:Ranked_Master:959996536056586290>
        #\<:Ranked_Apex_Predator:959996543270797352>
        #makes fancy embed and sends it with one title
        embed = discord.Embed(colour=discord.Colour.red())
        embed.set_footer(text=USER_name + ' is Currently ' + USER_online, icon_url=USER_onlineimg)
        embed.add_field(name=USER_name+ '\'s Apex Stats on ' + plat,value='ㅤ'
                        +'\n**⇒ Level: **' + USER_level
                        +'\n**⇒ BR Rank: **' + EMOJI_ranked[BR_rank] + ' ' + BR_rank + ' ' + BR_rankdiv
                        +'\n**⇒ Arenas Rank: **' + EMOJI_ranked[ARENA_rank] + ' ' + ARENA_rank + ' ' + ARENA_rankdiv,
                        inline=False)
        embed.set_thumbnail(url=LEGEND_img)
        await ctx.send(embed=embed)
    else:
        await ctx.send('Incorrect platform. Try out \'**.apexhelp**\' for assistance.')

@client.command()
async def apexrank(ctx,user,plat,mode):
    plat = plat.upper()
    plats = ['PC', 'PS4', 'X1']

    mode = mode.lower()
    modes = ['arena', 'arenas', 'br', 'battleroyale']

    if plat not in plats:
        await ctx.send('Please enter a valid platform.')
    else:
        if mode not in modes:
            await ctx.send('Please enter a valid ranked game mode. \'arena\', \'arenas\', \'br\', \'battleroyale\'')
        else:
            if mode == 'arena':
                pass
            elif mode == 'arenas':
                mode = 'arena'
            elif mode == 'br':
                pass
            else:
                mode = 'br'

            link = 'https://api.mozambiquehe.re/bridge?version=5&platform=' + plat + '&player=' + user + '&auth=3xbPqYMzLkHpKf94caUH'
            r = requests.get(link, auth=('user', 'pass'))
            all_stats = r.text

            if all_stats == '{"Error":"Unable to contact our Origin auth sub-server."}':
                await ctx.send('Uh oh! Looks like we can\'t reach the Apex servers right now. Try this command later!')
            elif all_stats == '{"Error":"All services are currently down for scheduled maintenance."}':
                await ctx.send('Uh oh! Looks like the servers are down for maintenance. Try this command again later.')
            elif all_stats == '{"Error":"Player ' + user + ' not found (code 102 - from origin backup api)"}':
                await ctx.send('Unknown player name. Make sure you\'re using your **Origin** username!')
            elif all_stats == '{"Error":"Player ' + user + ' not found (code 103 - skipping  origin backup api)"}':
                await ctx.send('Unknown player name. Make sure you\'re using your **Origin** username!')
            else:

                USER_name = all_stats.split('name": "')[1]
                USER_name = USER_name.split('"')[0]

                USER_info = all_stats.split('realtime')[1]
                USER_info = USER_info.split('legends"')[0]
                USER_info = USER_info.split('isOnline": ')[1]
                USER_online = USER_info.split(',')[0]
                if USER_online == '1':
                    USER_online = 'Online'
                    USER_onlineimg = 'https://upload.wikimedia.org/wikipedia/commons/thumb/0/0e/Ski_trail_rating_symbol-green_circle.svg/1200px-Ski_trail_rating_symbol-green_circle.svg.png'
                else:
                    USER_online = 'Offline'
                    USER_onlineimg = 'https://upload.wikimedia.org/wikipedia/commons/thumb/0/02/Red_Circle%28small%29.svg/2048px-Red_Circle%28small%29.svg.png'

                NEXTRANK_lib = {'Bronze 4': 'Bronze 3', 'Bronze 3': 'Bronze 2', 'Bronze 2': 'Bronze 1','Bronze 1': 'Silver 4',
                                'Silver 4': 'Silver 3', 'Sivler 3': 'Silver 2', 'Silver 2': 'Sivler 1','Silver 1': 'Gold 4',
                                'Gold 4': 'Gold 3', 'Gold 3': 'Gold 2', 'Gold 2': 'Gold 1', 'Gold 1': 'Platinum 4',
                                'Platinum 4': 'Platinum 3', 'Platinum 3': 'Platinum 2', 'Platinum 2': 'Platinum 1','Platinum ': 'Diamond 4',
                                'Diamond 4': 'Diamond 3', 'Diamond 3': 'Diamond 2', 'Diamond 2': 'Diamond 1','Diamond 1': 'Masters',
                                'Masters':'Apex Predator'}

                EMBED_colorlib = {'Bronze':0x6e4a15, 'Silver':0x7a7671,'Gold':0xdec226,'Platinum':0x4ebfa9,
                                  'Diamond':0x39b6cc,'Masters':0xae4ad9,'Apex Predator':0xd12c1d}

                def progBar(percentcomplete):
                     #removed for simplicity

                def rankimggrab(imprank):
                    if imprank == 'Unranked':
                        imprank = 'unranked 4'
                    else:
                        pass
                    rlrank = ['Master','Apex Predator']
                    if imprank not in rlrank:
                        imprank = rank.split(' ')
                        imprank = imprank[0]+imprank[1]
                    else:
                        if imprank == 'Master':
                            imprank = 'master1'
                        else:
                            imprank = 'apexpredator1'
                    return 'https://api.mozambiquehe.re//assets//ranks//' + imprank.lower() + '.png'

                if mode == 'arena':
                    ARENA_ranked = all_stats.split('arena":')[1]
                    ARENA_ranked = ARENA_ranked.split('"battle')[0]
                    ARENA_rank = ARENA_ranked.split('Name": "')[1]
                    ARENA_rank = ARENA_rank.split('"')[0]
                    ARENA_rankdiv = ARENA_ranked.split('Div": ')[1]
                    ARENA_rankdiv = ARENA_rankdiv.split(',')[0]
                    rank = ARENA_rank + ' ' + ARENA_rankdiv
                    ARENA_rankprog = ARENA_ranked.split('Score": ')[1]
                    ARENA_rankprog = ARENA_rankprog.split(',')[0]
                    if rank == 'Unranked 4':
                        rank = 'Unranked'
                    else:
                        pass
                    RP_scale = {'Bronze 4': 1, 'Bronze 3': 400, 'Bronze 2': 800, 'Bronze 1': 1200,
                                'Silver 4': 1600, 'Silver 3': 2000, 'Silver 2': 2400, 'Silver 1': 2800,
                                'Gold 4': 3200, 'Gold 3': 3600, 'Gold 2': 4000, 'Gold 1': 4400,
                                'Platinum 4': 4800, 'Platinum 3': 5200, 'Platinum 2': 5600, 'Platinum 1': 6000,
                                'Diamond 4': 6400, 'Diamond 3': 6800, 'Diamond 2': 7200, 'Diamond 1': 7600,
                                'Master': 8000, 'Unranked': 0}

                else:  # BR ranked command__________
                    BR_ranked = all_stats.split('"rank":')[1]
                    BR_ranked = BR_ranked.split('"arena"')[0]
                    BR_rank = BR_ranked.split('Name": "')[1]
                    BR_rank = BR_rank.split('"')[0]
                    BR_rankdiv = BR_ranked.split('Div": ')[1]
                    BR_rankdiv = BR_rankdiv.split(',')[0]
                    if BR_rank == 'Master':
                        BR_pos = BR_ranked.split('PosPlatform": ')[1]
                        BR_pos = BR_pos.split(',')[0]
                        BR_rankdiv = '#' + BR_pos
                    elif BR_rank == 'Apex Predator':
                        BR_pos = BR_ranked.split('PosPlatform": ')[1]
                        BR_pos = BR_pos.split(',')[0]
                        BR_rankdiv = '#' + BR_pos
                    else:
                        pass
                    rank = BR_rank + ' ' + BR_rankdiv
                    if rank == 'Unranked 4':
                        rank = 'Bronze 4'

                    RP_scale = {'Bronze 4': '0', 'Bronze 3': '300', 'Bronze 2': '600', 'Bronze 1': '900',
                                'Silver 4': '1200', 'Silver 3': '1600', 'Silver 2': '2000', 'Silver 1': '2400',
                                'Gold 4': '2800', 'Gold 3': '3300', 'Gold 2': '3800', 'Gold 1': '4300',
                                'Platinum 4': '4800', 'Platinum 3': '5400', 'Platinum 2': '6000', 'Platinum 1': '6600',
                                'Diamond 4': '7200', 'Diamond 3': '7900', 'Diamond 2': '8600', 'Diamond 1': '9300',
                                'Master': '10000'}
                    BR_rankprog = BR_ranked.split('Score": ')[1]
                    BR_rankprog = BR_rankprog.split(',')[0]
                    BR_rankfloor = RP_scale[rank]
                    BR_ranknext = NEXTRANK_lib[rank]
                    BR_ranktop = RP_scale[BR_ranknext]
                    BR_tonextrank = int(BR_ranktop) - int(BR_rankprog)
                    BR_currprank = int(BR_ranktop) - int(BR_rankfloor)
                    BR_thrurank = int(BR_rankprog) - int(BR_rankfloor)
                    BR_percentcomplete = round(int(BR_thrurank) / int(BR_currprank) * 100)

                    BR_percentcomplete = str(BR_percentcomplete)
                    BR_tonextrank = str(BR_tonextrank)

                    rankimggrab(rank)

                    embed = discord.Embed(color=EMBED_colorlib[BR_rank])
                    embed.set_footer(text=USER_name + 'is Currently ' + USER_online, icon_url=USER_onlineimg)
                    embed.add_field(name=USER_name + '\'s Apex Ranked Battle Royale Stats on ' + plat, value="ㅤ"
                                    +'\n**⇒ Current Rank: **' + BR_rank + ' ' + BR_rankdiv
                                    +'\n**⇒ Progress: **' + BR_rankfloor + '---' + BR_rankprog + '---' + BR_ranktop
                                    +'\n**⇒ Completion:  **'+BR_percentcomplete+'%ㅤ*'+BR_tonextrank+' RP Left*'
                                    +'\n**⇒ Bar:ㅤ**' + progBar(int(BR_percentcomplete)),inline=False)
                    embed.set_thumbnail(url=rankimggrab(rank))
                    await ctx.send(embed=embed)

@client.command()
async def apexhelp(ctx):
    embed = discord.Embed(colour=discord.Colour.red())
    #embed.add_field(name="", value="", inline=False)
    embed.add_field(name='.apex [username] [platform]', value='Get an overview of your Apex stats. \n__[If you play on PC, use your Origin username, not Steam.]__', inline=False)
    embed.add_field(name=".apexplatform", value="See a list of all supported platforms for this bot.", inline=False)
    embed.set_footer(text='Get help with using the \'.apex\' command!')
    #embed.set_author(name='.apex Command Help')
    await ctx.send(embed=embed)

@client.command()
async def apexplatform(ctx):
    await ctx.send('Available Apex platforms: \'PC\', \'X1\', and \'PS4\'.')

@client.command()
async def apexpointchart(ctx):
    await ctx.send('https://cdn.discordapp.com/attachments/800246902376890368/959910008420724746/apexrankchart.PNG')

@client.command()
async def bot(ctx):
    await ctx.send('This bot has general purpose and moderation features. Use \'.help\' for a list of commands.')

@client.command()
async def weekly(ctx):
    options= Options()
    options.add_argument('--headless')
    options.add_argument('--disable-gpu')
    options.add_argument('--log-level=3')
    driver = webdriver.Chrome('/home/onebless/Desktop/chromedriver', chrome_options=options)
    driver.get('https://www.epicgames.com/store/en-US/free-games')
    elem = driver.find_element_by_xpath('//*[@id="dieselReactWrapper"]/div/div[4]/main/div[3]/div/div/div/div/div[3]/span/div/div/section/div/div[1]/div/div')
    actions = ActionChains(driver)
    actions.click(elem).perform()
    link = driver.current_url
    await ctx.send('Current free weekly game on Epic Games:\n' + link)

@client.command()
async def creator(ctx):
    await ctx.send('This was a project by Juneyspy#8008.')

def babelCommand(string):
    string = '**'+string.lower()+'**'
    strCount = len(string)
    fromEnd = 700 - strCount
    letter_lib = {1:'a',2:'b',3:'c',4:'d',5:'e',6:'f',7:'g',8:'h',9:'i',10:'j',11:'k',12:'l',13:'m',14:'n',15:'o',
                  16:'p',17:'q',18:'r',19:'s',20:'t',21:'u',22:'v',23:'w',24:'x',25:'y',26:'z',27:'.',28:','}
    x = 0
    final = ''
    while x != 900:
        choiceA = randint(1,28)
        final = final + letter_lib[choiceA]
        x += 1
    locStart = randint(1,fromEnd)
    final = final[:locStart] + string.replace(' ','') +final[locStart + 1:]

    return final

@client.command()
async def babel(ctx,*,enter):

    await ctx.send(babelCommand(enter))
  

@client.command(pass_context=True)
async def help(ctx):
    #author = ctx.message.author
    embed = discord.Embed(colour=discord.Colour.blue())
    #embed.add_field(name="", value="", inline=False)
    embed.add_field(name="Bitches", value="You have a chance to get bitches.", inline=False)
    embed.add_field(name="Bot", value="What this bot is about.", inline=False)
    embed.add_field(name="Creator", value="Who made the bot.",inline=False)
    embed.add_field(name='Help', value='List of available commands.',inline=False)
    embed.add_field(name="Invite", value="Invite link.",inline=False)
    embed.add_field(name="Members", value="Count of people in the server.",inline=False)
    embed.add_field(name="Ping", value="A latency test.",inline=False)
    embed.add_field(name="Pong", value="A latency test.",inline=False)
    embed.add_field(name="Pokehelp", value="Poke Pack commands.", inline=False)
    embed.add_field(name="Purge [#]", value="[Requires Admin] Purges specified number of messages.", inline=False)
    embed.add_field(name="Time e/w", value="Gives the time of East or West coast.",inline=False)
    embed.add_field(name="Valorant [class]", value="Gives a random agent to play from given class.", inline=False)
    embed.add_field(name="Weekly", value="Gives a link to the free weekly game from Epic Games.", inline=False)
    embed.set_author(name='Command List')

    await ctx.author.send(embed=embed)

@client.command()
async def invite(ctx):
    await ctx.send('https://discord.com/oauth2/authorize?client_id=772662830478000159&scope=bot&permissions=8')

@client.command(aliases=['8ball'])
async def _8ball(ctx,*q):
    c = randint(1,3)
    if q:
        if c == 1:
            sc = 'Yes'
        if c == 2:
            sc = 'No'
        if c == 3:
            sc = 'Maybe'
        await ctx.send(sc)
    else:
        await ctx.send('Please enter a question for the 8-ball to answer')

@client.command()
async def members(ctx):
    await ctx.send(ctx.guild.member_count)

@client.command()
async def ping(ctx):
    await ctx.send(f'Pong! :ping_pong: {round(client.latency * 1000)} ms')

@client.command()
async def pong(ctx):
    await ctx.send(f':ping_pong: Ping! {round(client.latency * 1000)} ms')

@client.command()
async def random(ctx):
    await ctx.send(randint(1,10))

@client.command()
async def time(ctx, z):
    if z == 'e':
        await ctx.send(timee())
    elif z == 'w':
        await ctx.send(timew())
    else:
        await ctx.send('Make sure you only use \'e\' or \'w\' after \'.time\'!')

@client.listen('on_message')
async def messages(message):
    if 'vibinator' in message.content:
        await message.channel.send('This bot has general purpose and moderation features. Use \'.help\' for a list of commands.')

#Start of Poke Packs bot

baseSetPull():
    #removed for simplicity

@client.command()
async def pokehelp(ctx):
    embed = discord.Embed(colour=discord.Colour.red())
    #embed.add_field(name="Start", value="Start your Poke Pack opening adventure.", inline=False)
    embed.add_field(name="Packs", value="See what packs are available.", inline=False)
    embed.add_field(name="Open [pack]", value="Open up Poke Packs.", inline=False)
    # embed.add_field(name="mypulls", value="Display all of your Poke Pack cards.", inline=False)
    embed.set_author(name='Command List')
    await ctx.send(embed=embed)

@client.command()
async def packs(ctx):
    await ctx.send('The current packs available are:\nBase Set (aka \'base\')')

@client.command()
async def open(ctx,pack):
    if pack.lower() == 'base':
        await ctx.send(baseSetPull())
    else:
        await ctx.send('This pack currently is unavailable. Try ***-packs*** to see packs available to open.')

client.run('Key goes here!')
