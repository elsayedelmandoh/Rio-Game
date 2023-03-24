import random
import sys
import os
#class NewGame():
all = [
	'a_tree_black',
	'2_tree_black',
	'3_tree_black',
	'4_tree_black',
	'5_tree_black',
	'6_tree_black',
	'7_tree_black',
	'8_tree_black',
	'9_tree_black',
	'10_tree_black',
	'a_3enab_black',
	'2_3enab_black',
	'3_3enab_black',
	'4_3enab_black',
	'5_3enab_black',
	'6_3enab_black',
	'7_3enab_black',
	'8_3enab_black',
	'9_3enab_black',
	'10_3enab_black',
	'a_heart_red',
	'2_heart_red',
	'3_heart_red',
	'4_heart_red',
	'5_heart_red',
	'6_heart_red',
	'7_heart_red',
	'8_heart_red',
	'9_heart_red',
	'10_heart_red',
	'a_rhombus_red',-
	'2_rhombus_red',
	'3_rhombus_red',
	'4_rhombus_red',
	'5_rhombus_red',
	'6_rhombus_red',
	'7_rhombus_red',
	'8_rhombus_red',
	'9_rhombus_red',
	'10_rhombus_red',
	'j_red_king',
	'j_red_prince',
	'k_red_king',
	'k_red_prince',
	'k_black_king',
	'k_black_prince',
	'j_black_king',
	'j_black_prince',
	'q_black_queen',
	'q_black_princess',
	'q_red_queen',
	'q_red_princess'
]
passed = 0
def mainpapers():
	mainpapers = []
	for i in range(4):
		i = random.choice(all)
		mainpapers.append(i)
	return mainpapers
def mypapers():
	while True:
		mypapers = []
		for x in range(4):
			x = random.choice(all)
			mypapers.append(x)
		if mypapers[0] == mypapers[1] == mypapers[2] == mypapers[3]:
			continue
		else:
			break
	return mypapers
def botplayeasy(botpapers,mainpaper):
	if botpapers[0] == mainpaper[0]:
		wanted = mainpaper[0]
	elif botpapers[0] == mainpaper[1]:
		wanted = mainpaper[1]
	elif botpapers[0] == mainpaper[2]:
		wanted = mainpaper[2]
	elif botpapers[0] == mainpaper[3]:
		wanted = mainpaper[3]
	elif botpapers[1] == mainpaper[0]:
		wanted = mainpaper[0]
	elif botpapers[1] == mainpaper[1]:
		wanted = mainpaper[1]
	elif botpapers[1] == mainpaper[2]:
		wanted = mainpaper[2]
	elif botpapers[1] == mainpaper[3]:
		wanted = mainpaper[3]
	elif botpapers[2] == mainpaper[0]:
		wanted = mainpaper[0]
	elif botpapers[2] == mainpaper[1]:
		wanted = mainpaper[1]
	elif botpapers[2] == mainpaper[2]:
		wanted = mainpaper[2]
	elif botpapers[2] == mainpaper[3]:
		wanted = mainpaper[3]
	elif botpapers[3] == mainpaper[0]:
		wanted = mainpaper[0]
	elif botpapers[3] == mainpaper[1]:
		wanted = mainpaper[1]
	elif botpapers[3] == mainpaper[2]:
		wanted = mainpaper[2]
	elif botpapers[3] == mainpaper[3]:
		wanted = mainpaper[3]
	else:
		wanted = random.choice(mainpaper)
	while True:
		notwanted = random.choice(botpapers)
		if notwanted == wanted:
			continue
		else:
			break
	botpapers.append(wanted)
	botpapers.remove(notwanted)
	mainpaper.append(notwanted)
	mainpaper.remove(wanted)
	return botpapers, mainpaper
def myplay(mypapers,mainpap,passed):
	while True:
		wantedplayer = input("You Want From Main:")
		if wantedplayer != '':
			if 3 >= int(wantedplayer) >= 0:
				while True:
					notwantedplayer = input("You Dont Want From Your Papers:")
					if 3 >= int(notwantedplayer) >= 0:
						break
					else:
						continue
				wantedplayer = mainpap[int(wantedplayer)]
				notwantedplayer = mypapers[int(notwantedplayer)]
				mypapers.append(wantedplayer)
				mypapers.remove(notwantedplayer)
				mainpap.append(notwantedplayer)
				mainpap.remove(wantedplayer)
				break
			else:
				continue
		else:
			passed +=1
			break
	return mypapers,mainpap
def botplayhard(bothardpapers,mainpape,passed):
	f_eq_s = False
	f_eq_t = False
	f_eq_four = False
	s_eq_t = False
	s_eq_four = False
	t_eq_four = False
	f_eq_s_eq_t = False
	f_eq_s_eq_four = False
	s_eq_t_eq_four = False
	f_eq_t_eq_four = False
	if bothardpapers[0] == bothardpapers[1]:
		f_eq_s = True
	if bothardpapers[0] == bothardpapers[2]:
		f_eq_t = True
	if bothardpapers[0] == bothardpapers[3]:
		f_eq_four = True
	if bothardpapers[1] == bothardpapers[2]:
		s_eq_t = True
	if bothardpapers[1] == bothardpapers[3]:
		s_eq_four = True
	if bothardpapers[2] == bothardpapers[3]:
		t_eq_four = True
	if f_eq_s and f_eq_t:
		f_eq_s_eq_t = True
	if f_eq_s and f_eq_four:
		f_eq_s_eq_four = True
	if s_eq_t and s_eq_four:
		s_eq_t_eq_four = True
	if f_eq_t and t_eq_four:
		f_eq_t_eq_four = True
	fm_eq_sm = False
	fm_eq_tm = False
	fm_eq_fourm = False
	sm_eq_tm = False
	sm_eq_fourm = False
	tm_eq_fourm= False
	fm_eq_sm_eq_tm = False
	fm_eq_sm_eq_fourm = False
	sm_eq_tm_eq_fourm = False
	fm_eq_tm_eq_fourm = False
	if mainpape[0] == mainpape[1]:
		fm_eq_sm = True
	if mainpape[0] == mainpape[2]:
		fm_eq_tm = True
	if mainpape[0] == mainpape[3]:
		fm_eq_fourm = True
	if mainpape[1] == mainpape[2]:
		sm_eq_tm = True
	if mainpape[1] == mainpape[3]:
		sm_eq_fourm = True
	if mainpape[2] == mainpape[3]:
		tm_eq_fourm = True
	if fm_eq_sm and fm_eq_tm:
		fm_eq_sm_eq_tm = True
	if fm_eq_sm and fm_eq_fourm:
		fm_eq_sm_eq_fourm = True
	if sm_eq_tm and sm_eq_fourm:
		sm_eq_tm_eq_fourm = True
	if fm_eq_tm and fm_eq_fourm:
		fm_eq_tm_eq_fourm = True
	f_eq_fm = False
	f_eq_sm = False
	f_eq_tm = False
	f_eq_fourm = False
	s_eq_fm = False
	s_eq_sm= False
	s_eq_tm = False
	s_eq_fourm = False
	t_eq_fm = False
	t_eq_sm = False
	t_eq_tm = False
	t_eq_fourm = False
	four_eq_fm = False
	four_eq_sm = False
	four_eq_tm = False
	four_eq_fourm = False
	if bothardpapers[0] == mainpape[0]:
		f_eq_fm = True
	if bothardpapers[0] == mainpape[1]:
		f_eq_sm = True
	if bothardpapers[0] == mainpape[2]:
		f_eq_tm = True
	if bothardpapers[0] == mainpape[3]:
		f_eq_fourm = True
	if bothardpapers[1] == mainpape[0]:
		s_eq_fm = True
	if bothardpapers[1] == mainpape[1]:
		s_eq_sm = True
	if bothardpapers[1] == mainpape[2]:
		s_eq_tm = True
	if bothardpapers[1] == mainpape[3]:
		s_eq_fourm = True
	if bothardpapers[2] == mainpape[0]:
		t_eq_fm = True
	if bothardpapers[2] == mainpape[1]:
		t_eq_sm = True
	if bothardpapers[2] == mainpape[2]:
		t_eq_tm = True
	if bothardpapers[2] == mainpape[3]:
		t_eq_fourm = True
	if bothardpapers[3] == mainpape[0]:
		four_eq_fm = True
	if bothardpapers[3] == mainpape[1]:
		four_eq_sm = True
	if bothardpapers[3] == mainpape[2]:
		four_eq_tm = True
	if bothardpapers[3] == mainpape[3]:
		four_eq_fourm = True
	if f_eq_s == False and f_eq_t == False and f_eq_four == False and s_eq_t == False and s_eq_four == False and t_eq_four == False and f_eq_s_eq_t == False and f_eq_s_eq_four == False and s_eq_t_eq_four == False and f_eq_t_eq_four == False and fm_eq_sm == False and fm_eq_tm == False and fm_eq_fourm == False and sm_eq_tm == False and sm_eq_fourm == False and tm_eq_fourm == False and fm_eq_sm_eq_tm == False and fm_eq_sm_eq_fourm == False and sm_eq_tm_eq_fourm == False and fm_eq_tm_eq_fourm == False and f_eq_fm == False and f_eq_sm == False and f_eq_tm == False and f_eq_fourm == False and s_eq_fm == False and s_eq_sm == False and s_eq_tm == False and s_eq_fourm == False and t_eq_fm == False and t_eq_sm == False and t_eq_tm == False and t_eq_fourm == False and four_eq_fm == False and four_eq_sm == False and four_eq_tm == False and four_eq_fourm == False:
		wantedhard = random.choice((mainpape.append('pass')))
		if wantedhard == 'pass':
			passed += 1
			return bothardpapers,mainpape
		else:
			notwantedhard = random.choice(bothardpapers)
			bothardpapers.append(wantedhard)
			bothardpapers.remove(notwantedhard)
			mainpape.append(notwantedhard)
			mainpape.remove(wantedhard)
			return bothardpapers,mainpape
	else:
		if f_eq_fm == True and f_eq_s == False and f_eq_t == False and f_eq_four == False and s_eq_t == False and s_eq_four == False and t_eq_four == False and f_eq_s_eq_t == False and f_eq_s_eq_four == False and s_eq_t_eq_four == False and f_eq_t_eq_four == False and fm_eq_sm == False and fm_eq_tm == False and fm_eq_fourm == False and sm_eq_tm == False and sm_eq_fourm == False and tm_eq_fourm == False and fm_eq_sm_eq_tm == False and fm_eq_sm_eq_fourm == False and sm_eq_tm_eq_fourm == False and fm_eq_tm_eq_fourm == False and f_eq_sm == False and f_eq_tm == False and f_eq_fourm == False and s_eq_fm == False and s_eq_sm == False and s_eq_tm == False and s_eq_fourm == False and t_eq_fm == False and t_eq_sm == False and t_eq_tm == False and t_eq_fourm == False and four_eq_fm == False and four_eq_sm == False and four_eq_tm == False and four_eq_fourm == False:
			wantedhard = mainpape[0]
			notwantedhard = random.choice((bothardpapers.remove(wantedhard)))
		elif f_eq_sm == True and f_eq_fm == False and f_eq_s == False and f_eq_t == False and f_eq_four == False and s_eq_t == False and s_eq_four == False and t_eq_four == False and f_eq_s_eq_t == False and f_eq_s_eq_four == False and s_eq_t_eq_four == False and f_eq_t_eq_four == False and fm_eq_sm == False and fm_eq_tm == False and fm_eq_fourm == False and sm_eq_tm == False and sm_eq_fourm == False and tm_eq_fourm == False and fm_eq_sm_eq_tm == False and fm_eq_sm_eq_fourm == False and sm_eq_tm_eq_fourm == False and fm_eq_tm_eq_fourm == False and f_eq_tm == False and f_eq_fourm == False and s_eq_fm == False and s_eq_sm == False and s_eq_tm == False and s_eq_fourm == False and t_eq_fm == False and t_eq_sm == False and t_eq_tm == False and t_eq_fourm == False and four_eq_fm == False and four_eq_sm == False and four_eq_tm == False and four_eq_fourm == False:
			wantedhard = mainpape[1]
			notwantedhard = random.choice((bothardpapers.remove(wantedhard)))
		elif f_eq_tm == True and f_eq_fm == False and f_eq_s == False and f_eq_t == False and f_eq_four == False and s_eq_t == False and s_eq_four == False and t_eq_four == False and f_eq_s_eq_t == False and f_eq_s_eq_four == False and s_eq_t_eq_four == False and f_eq_t_eq_four == False and fm_eq_sm == False and fm_eq_tm == False and fm_eq_fourm == False and sm_eq_tm == False and sm_eq_fourm == False and tm_eq_fourm == False and fm_eq_sm_eq_tm == False and fm_eq_sm_eq_fourm == False and sm_eq_tm_eq_fourm == False and fm_eq_tm_eq_fourm == False and f_eq_sm == False and f_eq_fourm == False and s_eq_fm == False and s_eq_sm == False and s_eq_tm == False and s_eq_fourm == False and t_eq_fm == False and t_eq_sm == False and t_eq_tm == False and t_eq_fourm == False and four_eq_fm == False and four_eq_sm == False and four_eq_tm == False and four_eq_fourm == False:
			wantedhard = mainpape[2]
			notwantedhard = random.choice((bothardpapers.remove(wantedhard)))
		elif f_eq_fourm == True and f_eq_fm == False and f_eq_s == False and f_eq_t == False and f_eq_four == False and s_eq_t == False and s_eq_four == False and t_eq_four == False and f_eq_s_eq_t == False and f_eq_s_eq_four == False and s_eq_t_eq_four == False and f_eq_t_eq_four == False and fm_eq_sm == False and fm_eq_tm == False and fm_eq_fourm == False and sm_eq_tm == False and sm_eq_fourm == False and tm_eq_fourm == False and fm_eq_sm_eq_tm == False and fm_eq_sm_eq_fourm == False and sm_eq_tm_eq_fourm == False and fm_eq_tm_eq_fourm == False and f_eq_sm == False and f_eq_tm == False and s_eq_fm == False and s_eq_sm == False and s_eq_tm == False and s_eq_fourm == False and t_eq_fm == False and t_eq_sm == False and t_eq_tm == False and t_eq_fourm == False and four_eq_fm == False and four_eq_sm == False and four_eq_tm == False and four_eq_fourm == False:
			wantedhard = mainpape[3]
			notwantedhard = random.choice((bothardpapers.remove(wantedhard)))
		elif s_eq_fm == True and f_eq_fourm == False and f_eq_fm and f_eq_s == False and f_eq_t == False and f_eq_four == False and s_eq_t == False and s_eq_four == False and t_eq_four == False and f_eq_s_eq_t == False and f_eq_s_eq_four == False and s_eq_t_eq_four == False and f_eq_t_eq_four == False and fm_eq_sm == False and fm_eq_tm == False and fm_eq_fourm == False and sm_eq_tm == False and sm_eq_fourm == False and tm_eq_fourm == False and fm_eq_sm_eq_tm == False and fm_eq_sm_eq_fourm == False and sm_eq_tm_eq_fourm == False and fm_eq_tm_eq_fourm == False and f_eq_sm == False and f_eq_tm == False and s_eq_sm == False and s_eq_tm == False and s_eq_fourm == False and t_eq_fm == False and t_eq_sm == False and t_eq_tm == False and t_eq_fourm == False and four_eq_fm == False and four_eq_sm == False and four_eq_tm == False and four_eq_fourm == False:
			wantedhard = mainpape[0]
			notwantedhard = random.choice((bothardpapers.remove(wantedhard)))
		elif s_eq_sm == True and s_eq_fm == False and f_eq_fourm == False and f_eq_fm and f_eq_s == False and f_eq_t == False and f_eq_four == False and s_eq_t == False and s_eq_four == False and t_eq_four == False and f_eq_s_eq_t == False and f_eq_s_eq_four == False and s_eq_t_eq_four == False and f_eq_t_eq_four == False and fm_eq_sm == False and fm_eq_tm == False and fm_eq_fourm == False and sm_eq_tm == False and sm_eq_fourm == False and tm_eq_fourm == False and fm_eq_sm_eq_tm == False and fm_eq_sm_eq_fourm == False and sm_eq_tm_eq_fourm == False and fm_eq_tm_eq_fourm == False and f_eq_sm == False and f_eq_tm == False and s_eq_tm == False and s_eq_fourm == False and t_eq_fm == False and t_eq_sm == False and t_eq_tm == False and t_eq_fourm == False and four_eq_fm == False and four_eq_sm == False and four_eq_tm == False and four_eq_fourm == False:
			wantedhard = mainpape[1]
			notwantedhard = random.choice((bothardpapers.remove(wantedhard)))
		elif s_eq_tm == True and s_eq_sm == False and s_eq_fm == False and f_eq_fourm == False and f_eq_fm and f_eq_s == False and f_eq_t == False and f_eq_four == False and s_eq_t == False and s_eq_four == False and t_eq_four == False and f_eq_s_eq_t == False and f_eq_s_eq_four == False and s_eq_t_eq_four == False and f_eq_t_eq_four == False and fm_eq_sm == False and fm_eq_tm == False and fm_eq_fourm == False and sm_eq_tm == False and sm_eq_fourm == False and tm_eq_fourm == False and fm_eq_sm_eq_tm == False and fm_eq_sm_eq_fourm == False and sm_eq_tm_eq_fourm == False and fm_eq_tm_eq_fourm == False and f_eq_sm == False and f_eq_tm == False and s_eq_fourm == False and t_eq_fm == False and t_eq_sm == False and t_eq_tm == False and t_eq_fourm == False and four_eq_fm == False and four_eq_sm == False and four_eq_tm == False and four_eq_fourm == False:
			wantedhard = mainpape[2]
			notwantedhard = random.choice((bothardpapers.remove(wantedhard)))
		elif s_eq_fourm == True and s_eq_tm == False and s_eq_sm == False and s_eq_fm == False and f_eq_fourm == False and f_eq_fm and f_eq_s == False and f_eq_t == False and f_eq_four == False and s_eq_t == False and s_eq_four == False and t_eq_four == False and f_eq_s_eq_t == False and f_eq_s_eq_four == False and s_eq_t_eq_four == False and f_eq_t_eq_four == False and fm_eq_sm == False and fm_eq_tm == False and fm_eq_fourm == False and sm_eq_tm == False and sm_eq_fourm == False and tm_eq_fourm == False and fm_eq_sm_eq_tm == False and fm_eq_sm_eq_fourm == False and sm_eq_tm_eq_fourm == False and fm_eq_tm_eq_fourm == False and f_eq_sm == False and f_eq_tm == False and t_eq_fm == False and t_eq_sm == False and t_eq_tm == False and t_eq_fourm == False and four_eq_fm == False and four_eq_sm == False and four_eq_tm == False and four_eq_fourm == False:
			wantedhard = mainpape[3]
			notwantedhard = random.choice((bothardpapers.remove(wantedhard)))
		elif t_eq_fm == True and f_eq_fm == False and f_eq_s == False and f_eq_t == False and f_eq_four == False and s_eq_t == False and s_eq_four == False and t_eq_four == False and f_eq_s_eq_t == False and f_eq_s_eq_four == False and s_eq_t_eq_four == False and f_eq_t_eq_four == False and fm_eq_sm == False and fm_eq_tm == False and fm_eq_fourm == False and sm_eq_tm == False and sm_eq_fourm == False and tm_eq_fourm == False and fm_eq_sm_eq_tm == False and fm_eq_sm_eq_fourm == False and sm_eq_tm_eq_fourm == False and fm_eq_tm_eq_fourm == False and f_eq_sm == False and f_eq_tm == False and f_eq_fourm == False and s_eq_fm == False and s_eq_sm == False and s_eq_tm == False and s_eq_fourm == False and t_eq_sm == False and t_eq_tm == False and t_eq_fourm == False and four_eq_fm == False and four_eq_sm == False and four_eq_tm == False and four_eq_fourm == False:
			wantedhard = mainpape[0]
			notwantedhard = random.choice((bothardpapers.remove(wantedhard)))
		elif t_eq_sm == True and t_eq_fm == False and f_eq_fm == False and f_eq_s == False and f_eq_t == False and f_eq_four == False and s_eq_t == False and s_eq_four == False and t_eq_four == False and f_eq_s_eq_t == False and f_eq_s_eq_four == False and s_eq_t_eq_four == False and f_eq_t_eq_four == False and fm_eq_sm == False and fm_eq_tm == False and fm_eq_fourm == False and sm_eq_tm == False and sm_eq_fourm == False and tm_eq_fourm == False and fm_eq_sm_eq_tm == False and fm_eq_sm_eq_fourm == False and sm_eq_tm_eq_fourm == False and fm_eq_tm_eq_fourm == False and f_eq_sm == False and f_eq_tm == False and f_eq_fourm == False and s_eq_fm == False and s_eq_sm == False and s_eq_tm == False and s_eq_fourm == False and t_eq_tm == False and t_eq_fourm == False and four_eq_fm == False and four_eq_sm == False and four_eq_tm == False and four_eq_fourm == False:
			wantedhard = mainpape[1]
			notwantedhard = random.choice((bothardpapers.remove(wantedhard)))
		elif t_eq_tm == True and t_eq_sm == False and t_eq_fm == False and f_eq_fm == False and f_eq_s == False and f_eq_t == False and f_eq_four == False and s_eq_t == False and s_eq_four == False and t_eq_four == False and f_eq_s_eq_t == False and f_eq_s_eq_four == False and s_eq_t_eq_four == False and f_eq_t_eq_four == False and fm_eq_sm == False and fm_eq_tm == False and fm_eq_fourm == False and sm_eq_tm == False and sm_eq_fourm == False and tm_eq_fourm == False and fm_eq_sm_eq_tm == False and fm_eq_sm_eq_fourm == False and sm_eq_tm_eq_fourm == False and fm_eq_tm_eq_fourm == False and f_eq_sm == False and f_eq_tm == False and f_eq_fourm == False and s_eq_fm == False and s_eq_sm == False and s_eq_tm == False and s_eq_fourm == False and t_eq_fourm == False and four_eq_fm == False and four_eq_sm == False and four_eq_tm == False and four_eq_fourm == False:
			wantedhard = mainpape[2]
			notwantedhard = random.choice((bothardpapers.remove(wantedhard)))
		elif t_eq_fourm == True and t_eq_tm == False and t_eq_sm == False and t_eq_fm == False and f_eq_fm == False and f_eq_s == False and f_eq_t == False and f_eq_four == False and s_eq_t == False and s_eq_four == False and t_eq_four == False and f_eq_s_eq_t == False and f_eq_s_eq_four == False and s_eq_t_eq_four == False and f_eq_t_eq_four == False and fm_eq_sm == False and fm_eq_tm == False and fm_eq_fourm == False and sm_eq_tm == False and sm_eq_fourm == False and tm_eq_fourm == False and fm_eq_sm_eq_tm == False and fm_eq_sm_eq_fourm == False and sm_eq_tm_eq_fourm == False and fm_eq_tm_eq_fourm == False and f_eq_sm == False and f_eq_tm == False and f_eq_fourm == False and s_eq_fm == False and s_eq_sm == False and s_eq_tm == False and s_eq_fourm == False and t_eq_fourm == False and four_eq_fm == False and four_eq_sm == False and four_eq_tm == False and four_eq_fourm == False:
			wantedhard = mainpape[3]
			notwantedhard = random.choice((bothardpapers.remove(wantedhard)))
		elif four_eq_fm == True and t_eq_fourm == False and t_eq_tm == False and t_eq_sm == False and t_eq_fm == False and f_eq_fm == False and f_eq_s == False and f_eq_t == False and f_eq_four == False and s_eq_t == False and s_eq_four == False and t_eq_four == False and f_eq_s_eq_t == False and f_eq_s_eq_four == False and s_eq_t_eq_four == False and f_eq_t_eq_four == False and fm_eq_sm == False and fm_eq_tm == False and fm_eq_fourm == False and sm_eq_tm == False and sm_eq_fourm == False and tm_eq_fourm == False and fm_eq_sm_eq_tm == False and fm_eq_sm_eq_fourm == False and sm_eq_tm_eq_fourm == False and fm_eq_tm_eq_fourm == False and f_eq_sm == False and f_eq_tm == False and f_eq_fourm == False and s_eq_fm == False and s_eq_sm == False and s_eq_tm == False and s_eq_fourm == False and t_eq_fourm == False and four_eq_sm == False and four_eq_tm == False and four_eq_fourm == False:
			wantedhard = mainpape[0]
			notwantedhard = random.choice((bothardpapers.remove(wantedhard)))
		elif four_eq_sm == True and four_eq_fm == False and t_eq_fourm == False and t_eq_tm == False and t_eq_sm == False and t_eq_fm == False and f_eq_fm == False and f_eq_s == False and f_eq_t == False and f_eq_four == False and s_eq_t == False and s_eq_four == False and t_eq_four == False and f_eq_s_eq_t == False and f_eq_s_eq_four == False and s_eq_t_eq_four == False and f_eq_t_eq_four == False and fm_eq_sm == False and fm_eq_tm == False and fm_eq_fourm == False and sm_eq_tm == False and sm_eq_fourm == False and tm_eq_fourm == False and fm_eq_sm_eq_tm == False and fm_eq_sm_eq_fourm == False and sm_eq_tm_eq_fourm == False and fm_eq_tm_eq_fourm == False and f_eq_sm == False and f_eq_tm == False and f_eq_fourm == False and s_eq_fm == False and s_eq_sm == False and s_eq_tm == False and s_eq_fourm == False and t_eq_fourm == False and four_eq_tm == False and four_eq_fourm == False:
			wantedhard = mainpape[1]
			notwantedhard = random.choice((bothardpapers.remove(wantedhard)))
		elif four_eq_tm == True and four_eq_sm == False and four_eq_fm == False and t_eq_fourm == False and t_eq_tm == False and t_eq_sm == False and t_eq_fm == False and f_eq_fm == False and f_eq_s == False and f_eq_t == False and f_eq_four == False and s_eq_t == False and s_eq_four == False and t_eq_four == False and f_eq_s_eq_t == False and f_eq_s_eq_four == False and s_eq_t_eq_four == False and f_eq_t_eq_four == False and fm_eq_sm == False and fm_eq_tm == False and fm_eq_fourm == False and sm_eq_tm == False and sm_eq_fourm == False and tm_eq_fourm == False and fm_eq_sm_eq_tm == False and fm_eq_sm_eq_fourm == False and sm_eq_tm_eq_fourm == False and fm_eq_tm_eq_fourm == False and f_eq_sm == False and f_eq_tm == False and f_eq_fourm == False and s_eq_fm == False and s_eq_sm == False and s_eq_tm == False and s_eq_fourm == False and t_eq_fourm == False and four_eq_fourm == False:
			wantedhard = mainpape[2]
			notwantedhard = random.choice((bothardpapers.remove(wantedhard)))
		elif four_eq_fourm == True and four_eq_tm == False and four_eq_sm == False and four_eq_fm == False and t_eq_fourm == False and t_eq_tm == False and t_eq_sm == False and t_eq_fm == False and f_eq_fm == False and f_eq_s == False and f_eq_t == False and f_eq_four == False and s_eq_t == False and s_eq_four == False and t_eq_four == False and f_eq_s_eq_t == False and f_eq_s_eq_four == False and s_eq_t_eq_four == False and f_eq_t_eq_four == False and fm_eq_sm == False and fm_eq_tm == False and fm_eq_fourm == False and sm_eq_tm == False and sm_eq_fourm == False and tm_eq_fourm == False and fm_eq_sm_eq_tm == False and fm_eq_sm_eq_fourm == False and sm_eq_tm_eq_fourm == False and fm_eq_tm_eq_fourm == False and f_eq_sm == False and f_eq_tm == False and f_eq_fourm == False and s_eq_fm == False and s_eq_sm == False and s_eq_tm == False and s_eq_fourm == False and t_eq_fourm == False:
			wantedhard = mainpape[3]
			notwantedhard = random.choice((bothardpapers.remove(wantedhard)))
botpa = mypapers()
mainpa = mainpapers()
mypa = mypapers()
#while True:
#	try:
#		if passed >= 4:
#			mainpa = mainpapers()
#			passed = 0
#		print("Main:")
#		n = 0
#		for g in mainpa:
#			print(f"{n}-{g}")
#			n += 1
#		print('-----------------------------------')
#		print("You:")
#		n = 0
#		for s in mypa:
#			print(f"{n}-{s}")
#			n += 1
#		mypa,mainpa = myplay(mypa,mainpa,passed)
#		if mypa[0] == mypa[1] == mypa[2] == mypa[3]:
#			print('You Won!')
#			break
#		else:
#			os.system('clear')
#		botpa,mainpa = botplay(botpa,mainpa)
#		if botpa[0] == botpa[1] == botpa[2] == botpa[3]:
#			print("You Lost ):")
#			break
#		else:
#			continue
#	except KeyboardInterrupt :
#		os.system('clear')
#		os.system('figlet BYE')
#		break
#sys.exit()
