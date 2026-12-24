# Batch 13: QS order 241-260. Facts read on the schools' own pages 24 Dec 2026.
# fit: r=[lo,hi] middle 80% | avg (m='median' when it is one) | min = advised or required. No fees, salaries or award amounts.
# dates: rounds with a full date, or roll=(short line, sentence) when the school gives no fixed or no dated deadline.
READ='2026-12-24'
C=[]
def S(slug,**k):C.append((slug,k))
def c(id,n,q=None,full=None,fit=None):return dict(id=id,n=n,q=q,full=full,fit=fit)
def offers(y,p,by,src,when='within 3 months'):return dict(s=f'{round(float(p))}% got offers',big=f'{p}%',t=f'of job seekers in the Class of {y} had an offer {when}',by=by,src=src)
def jobs(p,t,by,src):return dict(s=f'{round(float(p))}% got jobs',big=f'{p}%',t=t,by=by,src=src)


S('esce-ecole-superieure-de-commerce-exterieur',short='ESCE',site='https://www.esce.fr/en/',route='gen-pg',main='management',
 courses=[c('management','Management',1,'Master in Management',dict(engNote='ESCE gives you its own 1-hour English test online. It shows no lowest score.',note='You can join the 4th year with a 3-year degree. Part of the interview is in English.',src='esce.fr, Dec 2026')),
  'Master of Science (1 or 2 years)'],
 dates=dict(intake='Fall 2027',url='https://www.esce.fr/en/admissions-to-3rd-and-4th-year-master-in-management/',rounds=[('January date','2027-01-21'),('February date','2027-02-04'),('March date','2027-03-04'),('April date','2027-04-08'),('May date','2027-05-20'),('July date','2027-07-01')]))

S('essca-school-of-management',short='ESSCA',site='https://www.essca.eu/en/',route='gen-pg',main='management',
 courses=[c('management','Management',1,'Master in Management',dict(engNote='You need an English test, unless you studied in English for a year. ESSCA shows no lowest score.',note='You need a 3-year degree. A GMAT is optional, and there is an online interview.',src='essca.eu, Dec 2026')),
  'Master in Management and Business Engineering','MSc in Global Business Management','MSc in International Luxury Management'],
 dates=dict(intake='September 2027',url='https://www.essca.eu/en/programmes/all-programmes/master-in-management-programme/admissions/',roll=('Ask us for the date','The page we could read still shows 2026, when students from abroad could apply until 30 June. ESSCA answers as applications come in, so apply early.')))

S('isc-paris',short='ISC Paris',site='https://www.iscparis.com/en/',route='gen-pg',main='management',
 courses=[c('management','Management',1,'Master in Management',dict(engNote='ISC Paris checks your English in the interview or with a test. Students also need 785 in TOEIC or 79 in TOEFL to complete its international track.',note='You can join after 2 or 3 years of college.',src='iscparis.com, Dec 2026')),
  'Master in International Business Management','MSc International Marketing','MSc Luxury Management','MSc Hospitality Management and Marketing'],
 dates=dict(intake='September 2027',url='https://www.iscparis.com/en/international-admissions/',roll=('Monthly until July','For students from abroad, ISC Paris holds one exam session a month from November to July. Places are limited, so apply early.')))

S('ottawa-telfer',short='Telfer',site='https://telfer.uottawa.ca/en/',route='gen-pg',main='management',
 courses=[c('management','Management',1,'MSc in Management',dict(gmat=dict(min=555),gmatOld=dict(min=600),eng=dict(ielts=7,toefl=100,toeflNew=5,hard=1,note='In IELTS you need 7 in three parts and at least 6 in the other one.'),note='A GRE total of 310 also works. Telfer asks for a 4-year degree with about 75% on its own scale.',src='telfer.uottawa.ca, Dec 2026')),
  'MBA','Master of Health Administration'],
 aid=dict(s='By 1 December',t='There are a few admission scholarships. Only full applications sent by 1 December are looked at.'),
 dates=dict(intake='September 2027',url='https://telfer.uottawa.ca/en/mscmgt/admission/',rounds=[('First look','2026-12-01'),('If you live abroad','2027-03-01'),('If you are in Canada','2027-04-01'),('Canadians only','2027-06-01')]))

SG={'100':55,'h100':': at least 55%, or 50% from a top-tier college.','src':"Stirling's guide for India"}
SR=dict(gpa=SG,eng=dict(ielts=6,hard=1,note='Stirling also needs at least 5.5 in each IELTS part.'),note='Stirling asks for a second class honours degree.',src='stir.ac.uk, Dec 2026')
S('stirling-management-school-university-of-stirling',short='Stirling',site='https://www.stir.ac.uk/',route='uk-direct',main='marketing',
 courses=[c('management','Management',1),c('finance','Finance',2),c('msba','Business Analytics',3,'MSc Business Analytics',SR),
  c('marketing','Marketing',4,'MSc Marketing',SR),'MSc International Business','MSc Marketing Analytics'],
 aid=dict(s='For India',t='Stirling has a scholarship for students living in India who join a full-time course on campus. You get it without a form.'),
 dates=dict(intake='September 2027',url='https://www.stir.ac.uk/study/postgraduate/how-to-apply/',roll=('Open all year','Stirling shows no closing date for September. It asks students from abroad to apply as soon as they can.')))

UL=dict(eng=dict(ielts=6.5,toefl=90,toeflNew=4.5,hard=1,note='Limerick also needs at least 6.0 in each IELTS part.'),note='From India, Limerick asks for 55% to 70% overall. It depends on the course, and it normally wants a first division.',src="Limerick's guide for India, Dec 2026")
S('university-of-limerick',short='Limerick',site='https://www.ul.ie/',route='ie-pg',main='management',
 courses=[c('management','Management',1,'MSc International Management and Global Business',UL),c('finance','Finance',2,'MSc Finance',UL),
  c('msba','Business Analytics',3,'MSc Business Analytics',UL),c('marketing','Marketing',4,'MSc Marketing, Consumption and Society',UL)],
 aid=dict(s='Automatic',t='The business school has merit scholarships for students from outside the EU. There is no extra form. This is from the 2026 page.'),
 dates=dict(intake='September 2027',url='https://www.ul.ie/study/postgraduate/applying/faqs/applications',roll=('Ask us for the date','Limerick has not shown a 2027 date we could read. For 2026, students who need a visa had to apply by 1 July.')))

UE=dict(ielts=6.5,toefl=79,hard=1,note='')
UD=dict(intake='Fall 2027',url='https://www.uta.edu/academics/schools-colleges/business/graduate-business-services/gradbiz-admissions',rounds=[('Priority','2027-03-15'),('Final','2027-08-01')])
UN=dict(eng=UE,note='You need a GMAT or GRE for most courses, but waivers are given. It asks for at least 3.0 out of 4 in your last two years.',src='uta.edu, Dec 2026')
S('the-university-of-texas-at-arlington',short='UT Arlington',site='https://www.uta.edu/',route='us-direct',main='msba',
 courses=[c('management','Management',1),c('finance','Finance',2,None,UN),c('msba','Business Analytics',3,None,UN),'MS in Marketing Research'],
 dates=UD)

S('bentley-university',short='Bentley',site='https://www.bentley.edu/',route='us-direct',main='finance',
 courses=[c('finance','Finance',2,'MS in Finance',dict(eng=dict(ielts=7,toefl=100,hard=1,note=''),note='A test score is optional. If you send one, Bentley advises a GMAT of 600 or more. It checks 3-year degrees one by one.',src='bentley.edu, Dec 2026')),
  'MBA','MS in Business Analytics'],
 aid=dict(s='Paid jobs too',t='About 30 top MBA and MS students each year get a paid assistant job, usually for 15 hours a week.'),
 dates=dict(intake='August 2027',url='https://www.bentley.edu/graduate/apply/deadlines',rounds=['2026-11-01','2026-12-14','2027-02-01',('Advised if you live abroad','2027-06-01')]))

S('iit-stuart-school-of-business',short='Stuart',site='https://www.iit.edu/stuart',route='us-direct',main='finance',
 courses=[c('finance','Finance',2,'MS in Finance',dict(eng=dict(ielts=6.5,toefl=80,toeflNew=4.5,note='With a lower score you may still get in, with extra English classes.'),note='A GMAT or GRE is not needed. The university asks for at least 3.0 out of 4.',src='iit.edu, Dec 2026')),
  'MS in Financial Markets and Technology','MBA'],
 dates=dict(intake='Fall 2027',url='https://www.iit.edu/admissions-aid/graduate-admission/admission-dates-and-deadlines',rounds=[('Priority 1','2027-01-31'),('Priority 2','2027-04-15'),('If you live abroad','2027-06-15'),('If you are in the US','2027-07-15')]))

IE=dict(ielts=7,toefl=100,toeflNew=5,hard=1,note='Tippie also needs at least 6.0 in each IELTS part.')
S('iowa-tippie',short='Tippie',site='https://tippie.uiowa.edu/',route='us-direct',main='msba',
 courses=[c('finance','Finance',2,'online only',dict(eng=IE,note='This course is now fully online, so ask us before you plan a student visa for it. A GMAT or GRE is not needed. It asks for at least 3.0 out of 4.',src='tippie.uiowa.edu, Dec 2026')),
  c('msba','Business Analytics',3,'Full-time Master of Business Analytics',dict(eng=IE,note='A GMAT or GRE is optional. It asks for at least 3.0 out of 4.',src='tippie.uiowa.edu, Dec 2026'))],
 aid=dict(s='By 15 December',t='15 December is the priority date for awards based on merit.'),
 dates=dict(intake='August 2027',url='https://tippie.uiowa.edu/masters-business-analytics/full-time/admissions',rounds=[('Priority','2026-12-15'),('Last date for international','2027-03-15'),('US only','2027-06-15')]))

UB=dict(eng=dict(ielts=6,toefl=79,toeflNew=4,hard=1,note=''),note='A GMAT or GRE is not needed. UMass Boston does not count most 3-year Indian degrees, such as BA, BSc and BCom, as equal to a US degree. Ask us first if you have one.',src='umb.edu, Dec 2026')
S('umass-boston',short='UMass Boston',site='https://www.umb.edu/',route='us-direct',main='msba',
 courses=[c('finance','Finance',2,'MS in Finance',UB),c('msba','Business Analytics',3,'MS in Business Analytics',UB)],
 dates=dict(intake='Fall 2027',url='https://www.umb.edu/admissions/graduate-students/apply/program-requirements-contacts/',rounds=[('For the fall start','2027-06-15')]))

S('albers-seattle',short='Albers',site='https://www.seattleu.edu/business/',route='us-direct',main='msba',
 courses=[c('msba','Business Analytics',3,'MS in Business Analytics',dict(eng=dict(ielts=6.5,toefl=86,toeflNew=4.5,hard=1,note=''),note='With a 3-year degree you must send a GMAT or GRE. With a 4-year degree it is optional. It asks for at least 3.0 out of 4 in your last two years.',src='seattleu.edu, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://www.seattleu.edu/academics/all-programs/business-analytics-ms/admissions-process/',rounds=[('Last date for international','2027-03-01'),('US only','2027-04-01')]))

S('the-university-of-tampa-sykes',short='Sykes',site='https://www.ut.edu/',route='us-direct',main='msba',
 courses=[c('msba','Business Analytics',3,'MS in Business Analytics',dict(eng=dict(ielts=6.5,toefl=90,toeflNew=4.5,hard=1,note=''),note='You need a GMAT or GRE, and some waivers are given. It asks for at least 3.0 out of 4.',src='ut.edu, Dec 2026')),
  'MS in Finance','MBA'],
 dates=dict(intake='August 2027',url='https://www.ut.edu/graduate-degrees/graduate-international-admissions',roll=('By the end of May','There is no fixed closing date. For the August start, Tampa asks students from abroad to finish by the end of May. For January, finish by October.')))

S('texas-at-arlington',short='UT Arlington',site='https://www.uta.edu/',route='us-direct',main='marketing',
 courses=[c('marketing','Marketing',4,'MS in Marketing Research',dict(eng=dict(ielts=6.5,toefl=81,hard=1,note='This course needs 6.5 in every IELTS part.'),note='You need a GMAT or GRE, but waivers are possible. They look at your marks, college and work.',src='uta.edu, Dec 2026'))],
 dates=UD)

S('rmit-university-school-of-business-and-law',short='RMIT',site='https://www.rmit.edu.au/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'Master of Business Administration',dict(eng=dict(ielts=6.5,hard=1,note='RMIT also needs at least 6.0 in each IELTS part. It does not take tests done at home.'),workNote='Work is not needed for the 2-year MBA.',note="You need a bachelor's degree in any subject. With 2 years of related work or a business degree, you may finish in 1.5 years.",src='rmit.edu.au, Dec 2026')),
  'Master of Finance','Master of International Business'],
 dates=dict(intake='July 2027',url='https://www.rmit.edu.au/study-with-us/levels-of-study/postgraduate-study/masters-by-coursework/master-of-business-administration-mc199',roll=('Ask us for the date','The MBA starts in February, July and October for students from abroad. Ask us for the closing date, and apply early for your visa.')))

S('auburn-harbert',short='Harbert',site='https://harbert.auburn.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gmat=dict(r=[515,585]),eng=dict(ielts=6.5,toefl=79,toeflNew=4.5,hard=1,note=''),note='This is the middle half of the class. For the GRE it is 300 to 310. You can skip the test with 2 years of work and 3.5 out of 4, or with more work.',src='auburn.edu, Dec 2026'))],
 dates=dict(intake='Fall 2028',url='https://harbert.auburn.edu/degrees-programs/mba/full-time-mba/admissions.html',roll=('2027 is closed','The last date for students from abroad for fall 2027 was 15 December 2026. The next class for you is fall 2028. This time the first round closed on 15 October, so start early.')))

S('howard-university',short='Howard',site='https://business.howard.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'MBA',dict(engNote='Howard asks for 6.0 to 6.5 in IELTS. Ask us to confirm the TOEFL score, as its page still shows the old paper test.',work=dict(min=2),note='You need a GMAT or GRE. Howard shows no lowest score.',src='business.howard.edu, Dec 2026')),
  'Online MBA','Master of Accountancy'],
 dates=dict(intake='Fall 2027',url='https://admission.howard.edu/graduate',roll=('Open now','Howard says graduate applications for fall 2027 are open. We could not find the MBA closing date on its pages, so ask us.')))

S('san-francisco-masagung',short='Masagung',site='https://www.usfca.edu/management',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=dict(ielts=6.5,toefl=92,hard=1,note=''),workNote='2 years of work is liked, but not needed.',note='You can apply with a 3-year degree. The how-to-apply page says a GMAT or GRE is optional, but an older page asks for one. Ask us to confirm.',src='usfca.edu, Dec 2026'))],
 aid=dict(s='Automatic',t='Every applicant is looked at for a merit scholarship. There is no extra form.'),
 dates=dict(intake='Fall 2027',url='https://www.usfca.edu/management/graduate-admission-aid/deadlines',rounds=['2026-11-15','2027-01-15','2027-03-15',('Round 4, last for international','2027-05-15')]))

S('anglia-ruskin-university',short='ARU',site='https://www.aru.ac.uk/',route='uk-direct',main='mba',
 courses=[c('mba','MBA',0,'MBA International',dict(gpa={'100':50,'h100':': at least 50% to 59%, second division.','src':"ARU's guide for India"},eng=dict(ielts=6.5,hard=1,note=''),workNote='You also need some related work. ARU does not say how long.',note='ARU asks for a 2:2 honours degree or better.',src='aru.ac.uk, Dec 2026'))],
 dates=dict(intake='September 2027',url='https://www.aru.ac.uk/international/important-dates-and-deadlines',roll=('While places last','The MBA starts in January, May and September. ARU takes applications while there are places and enough time for your visa.')))

S('brigham-young-marriott',short='BYU Marriott',site='https://marriott.byu.edu/mba/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'MBA',dict(gpa=dict(avg4=3.5),gmat=dict(avg=628),eng=dict(ielts=7,toefl=100,toeflNew=4.5,hard=1,note='BYU also needs at least 6.0 in each IELTS part.'),work=dict(avg=4),workNote='You need at least 2 years.',note='These are the averages for the Class of 2025. A GRE or EA also works, and you can ask to skip the test.',src='marriott.byu.edu, Dec 2026'))],
 career=jobs(85,'of the Class of 2025 who were looking had a job within 3 months',[],'marriott.byu.edu, Dec 2026'),
 aid=dict(s='By Round 2',t='Round 2, on 11 December, is the priority date for scholarships.'),
 dates=dict(intake='Fall 2027',url='https://marriott.byu.edu/mba/admissions/at-a-glance/admission-criteria-2/',rounds=['2026-10-02','2026-12-11',('Round 3, last for international','2027-02-19'),('US only','2027-04-30')]))
