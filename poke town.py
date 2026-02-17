import random
import os
import time
biggners_pok=["charmender","bulbasaur","squdal","chicorita","pikachu","vulpix","drowzee","caterpie","odish","treeko"]
fire=["charmender","charmaleon","charlizard","vulpix","ninetail","madmar","growlihe","arcanine","ponyta","rapidash","marowak","moltre","cyndaquil","quilava","slugma"]
water=["squdal","corsola","worturtle","blastoise","horsea","psyduck","golduck","slowpoke","laprus","magicarp","piplup","goldeen","poliwag","poliwhirl","poliwrath","tentacool","tendacrule","slowepoke","slowbro","seel","dewgong","shellder"]
grass=["venasaure","bulbasaur","ivasaur","gloom","firegloom","trotera","chicorita","bayleef","meganium","odish","parar","paraset","bellsprout","weepinbell","victreebel","exeggcute","exeggutor","hippip","skiploom","sunflora","treeko","trekon",]
electric=["pikachu","richu","voltorb","electrode","electrabuz","jolteon","zapdos","mareep","flaaffy","pichu","zapdos","elekid","shinx"]
rock=["geodood","onix","stealix","sandshrow","graveler","golem","sandslash","goldix","rhyhorn","rhydon","omanyte","omaste","kabuto"]
bug=["caterpie",'metapod','butterfree','weedel','kakuno','beedrill','pincer','pineco','wurmple','silcoon','scyther','ledyba','ledian','spinarak',"ariados"]
gost=["honter","gastley","gengar","marowak","misdeavus","corsola","sableye"]
psychic=["abra","kadabra","alakazam","drowzee","hypno","espeon","psyduck","mew","mewtwo","wobbuffet","exeggute","exeggutor","mr.mine","latias","latios"]
#pokemon attak
fire_att=["ember","fire breath","fire flame","fire blast"]
water_att=["water gun","bubbol attak","hydro cannon","hydro pump"]
grass_att=["leaf blade","seed throw","vine web","solar beam"]
electric_att=["thunder bolt", "thunder blast","shock wave","discharge"]
rock_att=['head smash','rock throw',"rock blast","accelerock"]
bug_att=["bug bite","bug buzz","fell stinger","string shot"]
gost_att=["moongeist beam","shadow claw","curse","confuse ray"]
psychic_att=["psychic","psystrike","freezing glare","psychic fangs"]
HP=[130,140,150,160,170,180,190,200,210,220,230,240]
AP=[10,15,20,25,30,35,40,45,50]
ap=int()
player_choice=str()
# sequence and other stuff
name_cha=["kim","alex","jhon","brock","misty","gaare","uri","nim","jase","james","neo","tuma","tin","cortana","umavo","ela"]
bag={"pokeball":1,"potion":0}
pok = list(fire + water + grass + electric + rock+bug+gost+psychic)#list for random choice
pika=[fire,water,grass,electric, rock,bug,gost,psychic]
pok_att =[fire_att,water_att,grass_att,electric_att, rock_att,bug_att,gost_att,psychic_att]
seq=[electric,grass,fire,water,rock,grass,fire,electric,rock,grass,water,electric,rock,fire,psychic,gost,bug,water,grass,electric,bug,fire,psychic,gost,bug,fire]
starting_pokemon_list=[]
list_com=[]
list_key=[]
player_extra={}
small_prize=[50,60,70,80,90,100,110]
big_prize=[120,130,140,150,160,170,180]
curr_using=[] 
alpha=str()
money=int(100)
comp_using=[]
player_pok={}
comp_pok={}
print("Hello player.")
print("Press enter to start...",end='')
start=input()
cho=input("Do you want to load your previous progress?(yes or no): ")
def main():
    while True:
        print("""
1.) To find the pokemon enter ''FIND''         
2.) To fight with npc's enter ''FINDNPC''
3.) To go to pokrmon center type "POKEMON CENTER"
4.) To go to shop type "SHOP"
5.) To open bag type "BAG" 
6.) To change the pokemon type "CHANGE''
7.) To save the file type ''SAVE'' 
8.) To swich the pokemon type ''POKEMON SWICH''""")
        Play=input(">>> ").lstrip()
        if Play.upper()=="FIND":
            print("Wait a second, let me find a pokemon near you...")
            time.sleep(1.3)
            FIND()
        if Play.upper()=="FINDNPC":
            time.sleep(1)
            cha=random.choice(name_cha)
            print(cha," challange you")
            print("""enter "FIGHT" to fight the challanger
or enter "RUN" to escape""")
            pl_choic=input ("whats next >>>")
            if pl_choic.upper()=="FIGHT":
                FINDNPC()
            if pl_choic.upper()=="RUN":
                print("you are free to go")
                break
            else:
                break
        if Play.upper()=="CHANGE":
            CHANGE()
        if Play.upper()=="POKEMON CENTER":
            time.sleep(1)
            poke_center()
        if Play.upper()=="SHOP":
            time.sleep(1)
            shop()
        if Play.upper()=="BAG":
            print(name,"'s bag")
            print("Money:",money,"$")
            print(f"1. potion    quantity: {bag['potion']}\n  ")
            print(f"2. pokeball  quantity: {bag['pokeball']}\n ")
            print("player pokemons are ", player_pok)
        if Play.upper()=="SAVE":
            SAVE()
        if Play.upper()=="POKEMON SWICH":
            time.sleep(1)
            pok_swich()
def read_from_file(name):
    global player_pok
    global bag
    global player_extra
    global money
    with open(f"data_file\{name}\pok_list.txt", "r") as f:
        a = f.read().split()
        for i in range(len(a)):
            pok = a[i].split(",")
            player_pok[pok[0]] = int(pok[1])
          
        print(player_pok)
    with open (f"data_file\{name}\\bag.txt","r") as f1:
         for i in range(2):
             box=f1.readline().split(",")
             bag[box[0]]=int(box[1][:-1])
         m=f1.read().split(",")
         money=int(m[1])
         print("money:",m[1])
         print(bag)
    with open(f"data_file\{name}\player_extra.txt","r")as f3:
          c = f3.read().split()
            
          for i in range(len(c)):
              extra = c[i].split(",")
              player_extra[extra[0]] = extra[1]
                
          print(player_extra)
         
def write_to_file():
   global name
   global player_pok
   global bag
   with open(f"data_file\{name}\pok_list.txt", "w") as f:
        temp_str = ""
        for i in player_pok:
            temp_str += f"{i},{player_pok.get(i)}\n"
        f.write(temp_str)
        
   with open(f"data_file\{name}\\bag.txt", "w") as f1:
       temp_str = ""
       for i in bag:
           temp_str += f"{i},{bag.get(i)}\n"
       temp_str += f"money,{money}"
       f1.write(temp_str)
   with open(f"data_file\{name}\player_extra.txt", "w") as f2:
        temp_str = ""
        for i in player_extra:
            temp_str += f"{i},{player_extra.get(i)}\n"
        f2.write(temp_str)
def SAVE():
   global name
   path = f"D:\\pokemon  evolution\\data_file\\{name}"
   if not os.path.exists(path):
    os.makedirs(path)
    write_to_file()
    print("File saved successfully!")
   else:
       write_to_file()
       print("file is saved sucessfully!")

def comp_add():
   global alpha
   global comp_using
   global list_comp
   global list_com
   for i in range(0,1):
       a=random.randint(1,len(player_pok))
       for sel in range(0,a):
            alpha=random.choice(pok)
            list_com=list_com+[alpha]
            pok.remove(alpha)
            c=random.choice(HP)
            comp_pok[alpha]=c
            comp_using=random.choice(list_com)
       print("my pokemon",comp_pok)
       print("i chosse you  ",alpha)
def compare():
   global curr_using
   global comp_using
   global seq
   global ap
   for tr in range (2,25,3):
      if curr_using[0] in seq[tr]:
         if comp_using[0] in seq[tr ]or comp_using[0] in seq[tr+1] or comp_using[0] in seq[tr+2]:
            ap=ap
            break
         else:
            ap+=10
            break
      else :
         ("enter the valid input")
def compare_comp():
   global curr_using
   global comp_using
   global seq
   global ap
   for tr in range (2,25,3):
      if comp_using[0] in seq[tr]:
         if curr_using[0] in seq[tr ]or curr_using in seq[tr+1] or curr_using[0] in seq[tr+2]:
            ap=ap
            break
         else:
            ap+=10
            break
      else :
         ("enter the valid input")
         break
def shop():
    global money
    shop_item_dict = {'potion': [20, 40], 'pokeball': [50, 40]}
    
    print("AVAILABLE ITEMS")
    print(f"1. potion\n   Price: {shop_item_dict['potion'][0]}\n   Quantity: {shop_item_dict['potion'][1]}")
    print(f"2. pokeball\n   Price: {shop_item_dict['pokeball'][0]}\n   Quantity: {shop_item_dict['pokeball'][1]}")
    

    def purchase():
        global item
        global quantity
        global money
        global bag
        print(f"Your money: {money}")
        while True:
            input_ = input("Do you want to purchase an item? (yes/no)").lstrip()
            if input_ == 'yes':
                #check if the item exists in the dict
                while True:
                    try:
                        item = input("Enter the item you want to purchase: ").lstrip()
                        shop_item_dict[item]
                        quantity = int(input("Enter the quantity to purchase(max=5): ").lstrip())
                        if quantity > 5 or quantity <= 0:
                            print("Enter a number between 1 to 5")
                        elif quantity > shop_item_dict[item][1]:
                            print("Quanity more than what shop can offer.")
                        else:
                            costs = quantity * shop_item_dict[item][0]
                            if costs > money:
                                print("You dont have enough money to purchase it")
                                break
                            else:
                                money -= costs
                                shop_item_dict[item][1] -= quantity
                                bag[item]+=quantity
                                print("succesfully purchased")
                                break
                    except KeyError:
                        print("The entered item does not exist.")
                    except ValueError:
                        print("Enter a valid input.")
            elif input_ == 'no':
                break
            else:
                print("Input yes or no")
        


    purchase()
    print("you have",money)
    print("items left in shop",end='')
    print(shop_item_dict)
    
def poke_center():
    global player_pok
    print('''
----Hospital----
1) Heal pokemon
2) To go
''')
    while True:
        _input = input("Choose your option: ")
        if _input == '1':
            for i in player_pok.keys():
                print (f'Pokemon: {i}, health: {player_pok[i]}')
            while True:
                try:
                    pok_input = input("enter name of pokemon to heal: ")
                    player_pok[pok_input] #this is to check if pokemon exists or not
                    #only pokemon whos health is below 80 can heal (ofc u can change this)
                    if player_pok[pok_input] >= 80:
                        print(f"pokemon whose health is below 80 can be healed")
                    if pok_input=='2':
                        break
                    else:
                        player_pok[pok_input] =random.choice(HP)
                        print("pls wait a while")
                        time.sleep(1.5)
                        print("pokemon healed")
                        print(f"Your pokemon: {player_pok}")
                except KeyError:
                    print("Pokemon does not exist")
                    break
            break
        elif _input == '2':
            #to exit loop
            break
        else:
            print("Invalid option")

def CHANGE():
   global curr_using
   global player_choice
   global player_pok
   if len(player_pok)>1:
      print( "which pokemon you want to use ")
      player_choice=input(">>>")
      if player_choice.lower() in player_pok:
         if int(player_pok[player_choice])>0:
             if curr_using !=[]:
                curr_using.remove(curr_using[0])
                curr_using+=[player_choice]
             else:
                curr_using+=[player_choice]
         else:
            print("pokemon helth is low please go to pokemon center")  
      print(" now your current pokemon is ",player_choice) 
   else :
      print("you don't have pokemon to change" )
def CHANGE1(lis):
    global curr_using
    global player_choice
    global player_pok
    if len(player_pok)>1:
        print(player_pok)
        print( "which pokemon you want to use ")
        player_choice=input(">>>")
        if player_choice.lower() in lis:
           if int(player_pok[player_choice])>0:
               if curr_using !=[]:
                  curr_using.remove(curr_using[0])
                  curr_using+=[player_choice]
               else:
                  curr_using+=[player_choice]
           else:
              print("pokemon helth is low please go to pokemon center")  
        print(" now your current pokemon is ",player_choice) 
    else :
      print("you don't have pokemon to change" )
def pok_swich():
    global  player_pok
    global player_extra
    global list_key
    global player_choice
    for i in player_extra:
        list_key.append(i)
    print("extra pokemon",player_extra)
    player_choicee=input("enter the name of the pokmon from extra pokemon")
    if player_choicee.lower() in list_key:
        if len(player_pok)==6:
            player_choice1=input("you have to remove a pokemon>>")
            if player_choice1 != player_choice :
                if player_choice1 in player_pok:
                    player_extra[player_choice1]=player_pok[player_choice1]
                    player_pok[player_choicee]=player_extra[player_choicee]
                    del player_pok[player_choice1]
                    del player_extra[player_choicee]
                    print("now your pokemons are ",player_pok)
                    print("your extra pokemons are",player_extra)
                else :
                    print ("try again")
            else:
                print("you have chossed the current using pokemon,so you have to change it first ")
        if len(player_pok)<6:
            player_pok[player_choicee]=player_extra[player_choicee]
            player_extra.remove[player_choicee]
            print("now your pokemons are ",player_pok)
            print("your extra pokemons are",player_extra)
def FIND():
   global pok_att
   global pika
   global comp_using
   global money
   
   FOUND=random.choice(pok)
   print("Enter \"FIGHT\" to fight the pokemon\nEnter \"RUN\" to escape")
   print(FOUND,"pokemon found, what's next?")
  
   def FIGHT():
      global money
      global comp_using
      global player_choice
      global player_pok
      comp_using+=[FOUND]
      comp_pok[FOUND]=random.choice(HP)
      while comp_pok!={} and int(player_pok[player_choice])>0:
         for i in range(0,8,1):
            if curr_using[0] in pika[i]:
              print(pok_att[i])
              att_choice=input ("Enter the attack from above list>>> ").lstrip()
              if att_choice=="potion":
                 player_pok[player_choice]+=100
                 print("[Player]: Pokemon healed")
              if att_choice.lower() in pok_att[i]:
                 ap=random.choice(AP)
                 compare()
                 print("[Player pokemon]: Attack power: ",ap)
                 comp_pok[FOUND]=int(comp_pok[FOUND])-ap
                 print("[Wild Pokemon]: health: ",comp_pok[FOUND])
                 if int(comp_pok[FOUND])<=50:
                     print ('IF YOU WANT TO CATCH THIS POKEMON ENTER "CATCH"')
                     Play=input(">>> ").lstrip()
                     if Play.upper()=="CATCH":
                        if bag["pokeball"]>0:
                           bag["pokeball"]=int(bag["pokeball"])-1
                           if int(len(player_pok))<6:
                              player_pok[FOUND]=comp_pok[FOUND]
                              comp_pok.pop(FOUND)
                              comp_using.remove(FOUND)
                              print(player_pok)
                           if int(len(player_pok)) ==6 :
                              player_extra[FOUND]=comp_pok[FOUND]
                              comp_pok.pop(FOUND)
                              comp_using.remove(FOUND)
                           money+=random.choice(small_prize)
                           break
                        else:
                           print("You dont have pokeballs.")
                 if int(comp_pok[FOUND])<=0:
                    comp_pok.pop(FOUND)
                    comp_using.remove(FOUND)
                    print ("You won.")
                    small_price=random.choice(small_price)
                    money+=small_prize
                    break
                 if comp_using !=[]:
                    for j in range(0,8):
                        for l in range(0,1):
                            if comp_using[0] in pika[j]:
                              comp_att=random.choice(pok_att[j])
                              print( "[Wild Pokemon]: Attack: ",comp_att,"attack.")
                              comp_ap=random.choice(AP)
                              print("[Wild Pokemon]: Attack power:",comp_ap)
                              compare_comp()
                              player_pok[player_choice]=int(player_pok[player_choice])-comp_ap
                              if player_pok[player_choice]>0:
                                 print("[Player Pokemon]: Pokemon health:",player_pok[player_choice])

                              if int(player_pok[player_choice])<=0:
                                  for k in player_pok:
                                      if player_pok[k]>0:
                                          list_fin=[k]
                                          if list_fin !=[]:
                                              CHANGE1(list_fin)
                                              break
                                          else:
                                              poke_center()
   def RUN(play):
      CHECK=["RUN","FIGHT "]
      _chek=random.choice(CHECK)
      if play.upper()==_chek:
         print("You are free to go.")
      else :
         FIGHT()      
   Play=input(">>> ").lstrip()
   if Play.upper()=="FIGHT":
      FIGHT()
   if Play.upper()=="RUN":
      RUN(Play)
def FINDNPC():
   global player_pok
   global pok_att
   global curr_using
   global AP
   global HP
   global alpha
   global comp_pok
   global comp_using
   global money
   global big_prize
   global player_choice
   global list_com
   comp_
   add()
   while True:
      try : 
         if player_pok != {} and comp_pok !={}:
            if curr_using !=[]:
                  for i in range(0,8,1):
                        if curr_using[0] in pika[i]:
                           print(pok_att[i])
                           att_choice=input ("enter the attak from above list>>> ").lstrip()
                           if att_choice.lower() in pok_att[i]:
                               ap=random.choice(AP)
                               compare()
                               print("attak power is ",ap)
                               comp_pok[alpha]=int(comp_pok[alpha])-ap
                               print("health of computer pokemon  ",comp_pok[alpha])
                               if int(comp_pok[alpha])<=0:
                                  list_com.remove(alpha)
                                  if comp_pok!={}:
                                    print("oh! my pokemon is faint, don't worry i have another for you")
                                  if comp_pok=={}:
                                      print("oh! i loses")
                                      print("your reward")
                                      reward=random.choice(big_prize)
                                      money+=reward
                                      break
                                  if list_com==[] and comp_pok!={}:
                                      comp_add()
                           if int(comp_pok[alpha])>0:
                                if comp_using != []:
                                    for j in range(0,8):
                                        if comp_using in pika[j]:
                                            print(pok_att[j])
                                            comp_att= random.choice(pok_att[j])
                                            ap=random.choice(AP)
                                            compare_comp()
                                            print("attak power ",ap)
                                            player_pok[player_choice]-=ap
                                            print("health of player pokemon", player_pok[player_choice])
                                            if int(player_pok[player_choice])<=0:
                                                curr_using.remove(player_choice)
                                                print("your pokemon is faint so change it")
                                                print(player_pok)
                                                player_choice=input("enter the name of pokemon to change: ").lstrip()
                                                if (player_pok[player_choice]) >0:
                                                    curr_using+=player_choice 
                                                while True:
                                                    if  int(player_pok[player_choice]) > 0:
                                                        for k in player_pok:
                                                            if player_pok[k]>0:
                                                                list_fin=[k]
                                                                if list_fin !=[]:
                                                                    CHANGE1(list_fin)
                                                                else:
                                                                    poke_center()
                                    
                                                else:
                                                    print("pls try again")  
                                             
                                                                                            
                                              
                                                 
            if curr_using==[]:
               CHANGE()
                                        
         else:
             print("try again ")
      except ValueError:
         print ("ValueError:pls insert the corect value")
   
if start==""and cho.lstrip() =="no":
   print("Enter your name>>> ",end='')
   name=input().lstrip()
   beta=random.sample(biggners_pok,3)
   starting_pokemon_list+=beta
   print(starting_pokemon_list)
   print("You have to choose any one of these three: ",end='')
   player_choice=input().lstrip()
   while True:
      try:
         if player_choice in starting_pokemon_list:
            player_pok[player_choice]=random.choice(HP)
            print(player_pok)
            print ("[NOTE]: By default it is your current pokemon.")
            curr_using+=[player_choice]
            main()
         else:
            print("try again")
            break
      except ValueError:
          print("try again")

if start=="" and cho.upper().lstrip()=="YES":
    try:
        name=input("enter your previous name")
        read_from_file(name.lstrip())
        CHANGE()
        main()
        
    except FileNotFoundError:
        print("No such file found")
