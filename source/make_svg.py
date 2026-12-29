# Generates the Figma-ready screens. Every group has a name, so layers stay readable in Figma.
INK,GREEN,SOFT,SUN,BG,LINE,MUTE='#12312B','#0F6B4F','#DDEFE3','#FFD166','#F4F8F3','#C9D8CE','#4C655D'
F='font-family="Inter, Helvetica, Arial, sans-serif"'
def t(x,y,s,size=16,w=400,c=INK,a='start'):
    return f'<text x="{x}" y="{y}" {F} font-size="{size}" font-weight="{w}" fill="{c}" text-anchor="{a}">{s}</text>'
def r(x,y,w,h,fill,rx=16,st=None,sw=1.5):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"'+(f' stroke="{st}" stroke-width="{sw}"' if st else '')+'/>'
def g(i,*b): return f'<g id="{i}">'+''.join(b)+'</g>'
def cta(a,b): return g('Primary button',r(24,712,342,56,GREEN,28),t(195,746,a,17,600,'#FFFFFF','middle'))+g('Secondary link',t(195,804,b,16,500,GREEN,'middle'))
def bar(): return g('Status bar',t(24,34,'9:41',15,600),r(338,22,28,14,'none',4,INK),r(341,25,18,8,INK,2))
def base(n,*b): return g(n,r(0,0,390,844,BG,36,LINE),bar(),*b)
def screens():
    def need(y,a,b): return g('Need '+a,r(24,y,342,82,'#FFFFFF',16,LINE),t(44,y+35,a,17,700),t(44,y+61,b,15,400,MUTE))
    s1=base('1 Ask what they need',
      g('Greeting',t(24,132,'Good to see you',34,700),t(24,166,'What do you need today?',18,400,MUTE)),
      need(196,'I have a test coming up','Start with that chapter'),need(290,'I’m stuck on one topic','Go straight to it'),need(384,'Pick up where I stopped','Electrostatics'),
      g('Reassurance',r(24,490,342,88,SOFT,20),t(44,526,'10 minutes is enough for today.',16,600),t(44,554,'Nothing gets removed from your plan.',15,400,MUTE)),
      g('Secondary link',t(195,804,'See my full list',16,500,GREEN,'middle')))
    def opt(y,l,on=False):
        return g('Answer '+l,r(24,y,342,60,SOFT if on else '#FFFFFF',16,GREEN if on else LINE,2 if on else 1.5),t(44,y+37,l,17,600 if on else 400),t(346,y+37,'Correct',15,600,GREEN,'end') if on else '')
    s2=base('2 One quick session',
      g('Progress',t(24,92,'Question 1 of 3',15,500,MUTE),r(24,106,342,8,LINE,4),r(24,106,114,8,GREEN,4)),
      g('Question',t(24,166,'Two charges are moved twice',23,700),t(24,196,'as far apart. What happens',23,700),t(24,226,'to the force between them?',23,700)),
      opt(262,'It becomes half'),opt(334,'It becomes one quarter',True),opt(406,'It doubles'),
      g('Explanation',r(24,494,342,104,'#FFFFFF',16,LINE),t(44,528,'Why?',16,700),t(44,554,'Force falls with the square of the',15,400,MUTE),t(44,576,'distance: 1 ÷ 2² = 1/4.',15,400,MUTE)),
      cta('Next question','See the recap again'))
    days=[('Mon','Electrostatics'),('Tue','Current electricity'),('Wed',None),('Thu','Ray optics'),('Fri','Wave optics'),('Sat','Mixed practice'),('Sun',None)]
    rows=''
    for i,(d,n) in enumerate(days):
        y=222+i*62
        rows+=g('Day '+d,r(24,y,342,54,'#FFFFFF' if n else SUN,14,LINE if n else None),t(44,y+33,d,15,600,MUTE if n else INK),t(98,y+33,n or 'Flex day',17,600),t(346,y+33,'30 min' if n else 'Rest or catch up',14,400,MUTE if n else INK,'end'))
    def cov(y,n,on=False): return g('Chapter '+n,r(24,y,342,54,SOFT if on else '#FFFFFF',16,GREEN if on else LINE,2 if on else 1.5),t(44,y+34,n,17,600 if on else 400),t(346,y+34,'Covered',14,600,GREEN,'end') if on else '')
    s3=base('3 Credit for offline study',g('Heading',t(24,108,'Studied anything',30,700),t(24,144,'while you were away?',30,700),t(24,176,'From school, coaching or a book.',16,400,MUTE)),
      *[cov(204+i*64,n,n=='Magnetism') for i,n in enumerate(['Electrostatics','Current electricity','Magnetism','Ray optics','Wave optics','Semiconductors'])],
      g('Primary button',r(24,712,342,56,GREEN,28),t(195,746,'Update my week',17,600,'#FFFFFF','middle')))
    s4=base('4 A new week',g('Heading',t(24,108,'Your new week',32,700),t(24,138,'Built around your exam in 62 days.',16,400,MUTE)),
      g('Daily time',*[r(24+i*116,158,110,44,GREEN if i==1 else '#FFFFFF',22,None if i==1 else LINE)+t(79+i*116,186,v,15,600,'#FFFFFF' if i==1 else INK,'middle') for i,v in enumerate(['20 min','30 min','45 min'])]),rows,
      g('Primary button',r(24,712,342,56,GREEN,28),t(195,746,'See what moved',17,600,'#FFFFFF','middle')),g('Secondary link',t(195,804,'Change what I’ve covered',16,500,GREEN,'middle')))
    def mv(y,n,w): return g('Moved '+n,r(24,y,342,76,'#FFFFFF',16,LINE),t(44,y+33,n,18,600),t(44,y+57,w,15,400,MUTE))
    s5=base('5 A clear trade-off',g('Heading',t(24,108,'Moved to later',32,700),t(24,138,'Nothing has been removed.',16,400,MUTE)),
      mv(176,'Semiconductors','Now in week 2'),mv(264,'Magnetism','Marked as covered'),
      g('Reason',r(24,372,342,116,SOFT,20),t(44,408,'Why this order?',17,700),t(44,436,'Chapters that usually carry more',16),t(44,460,'exam marks come first.',16)),
      cta('Use this plan','Change daily time'))
    return [s1,s2,s3,s4,s5]
def sheet(cols=5):
    s=screens();gap=60;rows=-(-len(s)//cols);W=cols*390+(cols-1)*gap+80;H=rows*844+(rows-1)*gap+80
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+''.join(f'<g id="Frame {i+1}" transform="translate({40+(i%cols)*(390+gap)} {40+(i//cols)*(844+gap)})">{x}</g>' for i,x in enumerate(s))+'</svg>'
if __name__=='__main__':
    open('Restart_Screens_for_Figma.svg','w').write(sheet())
