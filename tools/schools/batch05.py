# Batch 5: QS order 81-100. Facts read on the schools' own pages 23 Dec 2026.
# fit: r=[lo,hi] middle 80% | avg (m='median' when it is one) | min = advised or required. No fees, salaries or award amounts.
# dates: rounds with a full date, or roll=(short line, sentence) when the school gives no fixed or no dated deadline.
READ='2026-12-23'
C=[]
def S(slug,**k):C.append((slug,k))
def c(id,n,q=None,full=None,fit=None):return dict(id=id,n=n,q=q,full=full,fit=fit)
def offers(y,p,by,src,when='within 3 months'):return dict(s=f'{round(float(p))}% got offers',big=f'{p}%',t=f'of job seekers in the Class of {y} had an offer {when}',by=by,src=src)
def jobs(p,t,by,src):return dict(s=f'{round(float(p))}% got jobs',big=f'{p}%',t=t,by=by,src=src)
ET='America/New_York'
TEST=lambda s:f'{s} needs an English test such as IELTS or TOEFL if your degree was not taught in English. Ask us for the exact score.'

S('florida-warrington',short='Warrington',site='https://warrington.ufl.edu/',route='us-direct',main='mim',
 courses=[c('mba','MBA',0,'Full-time MBA',dict(gpa=dict(avg4=3.4),eng=dict(ielts=6.5,toeflNew=4.5,hard=1,note='Florida also needs at least 4.0 in each part of the new TOEFL.'),work=dict(avg=4),workNote='The 1-year MBA needs at least 2 years.',note='The typical student had a GMAT of 615 or a GRE total of 315. Florida does not say if that is the new or the older GMAT. From abroad you can only apply in round 1, by 15 October of the year before.',src='warrington.ufl.edu and admissions.ufl.edu, Dec 2026')),
  c('mim','Management',1,'Master of Science in Management',dict(eng=dict(ielts=6.5,toeflNew=4.5,hard=1,note='Florida also needs at least 4.0 in each part of the new TOEFL.'),workNote='Made for graduates with less than 2 years of work.',note='No GMAT or GRE is needed. The course is for graduates in subjects other than business.',src='warrington.ufl.edu and admissions.ufl.edu, Dec 2026')),
  c('finance','Finance',2),
  'MS Business Analytics','MS Entrepreneurship','MS Finance and Technology','MS Information Systems and Operations Management','MS International Business','MS Marketing','MS Real Estate','Master of Accounting','Online MBA','Part-time Weekend MBA','Executive MBA'],
 career=dict(s='94% got offers',big='94%',t='of full-time MBA graduates of 2024-25 had a job offer within 3 months',by=[],src='warrington.ufl.edu, Dec 2026'),
 aid=dict(s='Based on merit',t='Florida gives scholarships based on merit to strong MBA students. Management students from abroad can apply for awards too.'),
 dates=dict(intake='Fall 2027',url='https://warrington.ufl.edu/graduate/masters-management/',rounds=[('If you apply from abroad','2027-01-15'),('US only, early','2027-03-01'),('US only, final','2027-05-01')]))

S('texas-a-m-mays',short='Mays',site='https://mays.tamu.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=dict(ielts=7,toeflNew=5,hard=1,note='Mays also needs at least 4.0 in each part of the new TOEFL.'),work=dict(min=3),note="Mays does not accept a 3-year degree from India on its own. You also need a master's degree or a passed CA final. A GMAT or GRE is needed unless Mays gives you a waiver, and it gives no minimum score.",src='mays.tamu.edu, Dec 2026')),
  c('management','Management',1),c('finance','Finance',2),c('msba','Business Analytics',3,'MS Analytics'),c('marketing','Marketing',4,'MS Marketing'),
  'MBA and MS Analytics','MS Accounting','MS Business','MS Entrepreneurial Leadership','MS Human Resource Management','MS Management Information Systems','MS Sport Business Analytics','MS Supply Chain and Analytics','Master of Real Estate','Flex Online MBA'],
 career=dict(s='96% got offers',big='96.3%',t='of MBA graduates had a job offer within 90 days',by=[],src='mays.tamu.edu, Dec 2026'),
 aid=dict(s='Apply by 28 Jan',t='Mays looks at MBA applicants for its fellowships if they apply by 28 January 2027.'),
 dates=dict(intake='Fall 2027',url='https://mays.tamu.edu/graduate/mba/full-time-mba/',rounds=['2026-10-30',('Last date for international','2027-01-28'),('Last date, US only','2027-05-26')]))

SM=dict(ielts=7,toefl=96,hard=1,note='')
S('maryland-smith',short='Smith',site='https://www.rhsmith.umd.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.25),eng=SM,work=dict(avg=6),note='You need a GMAT or GRE unless you qualify for a waiver, for example with 2 years of relevant work. The class scored between the 55th and 72nd percentile on the new GMAT.',src='rhsmith.umd.edu, Dec 2026')),
  c('mim','Management',1,'MS in Management Studies',dict(eng=SM,note='No GMAT or GRE is needed, but Smith welcomes strong scores.',src='rhsmith.umd.edu, Dec 2026')),
  c('finance','Finance',2,'Master of Finance'),
  c('msba','Business Analytics',3,'MS in Business Analytics and AI',dict(eng=SM,note='You need a GMAT or GRE. Smith can waive it if your degree was in a maths-based subject with 3.2 out of 4, 8 out of 10 or 80%, or if you have 2 years of relevant work.',src='rhsmith.umd.edu, Dec 2026')),
  c('marketing','Marketing',4),c('supply-chain','Supply Chain',5),
  'MS in Accounting','MS in Information Systems and AI','Flex MBA','Online MBA','Executive MBA'],
 career=dict(s='Nearly 4 in 5',big='4 in 5',t='or nearly that many, of full-time MBA graduates took a job within 3 months',by=[],src='rhsmith.umd.edu, Dec 2026'),
 aid=dict(s='Best by 15 Dec',t='Smith gives priority for MBA scholarships to students from abroad who apply by 15 December 2026.'),
 dates=dict(intake='Fall 2027',url='https://www.rhsmith.umd.edu/programs/full-time-mba/admissions',rounds=[('First date','2026-10-01'),('Second date','2026-11-01'),('Scholarship priority, abroad','2026-12-15'),('Scholarship priority, US','2027-01-15'),('Last date for international','2027-03-12'),('Last date, US only','2027-04-15')]))

NE=dict(ielts=6.5,hard=1,note='Newcastle also needs at least 6.0 in each IELTS part.')
N22={'10':6.3,'100':63,'low':{'10':5.8,'100':58,'t':'less for some colleges'},'h10':': 5.8 to 6.3, depending on your university.','h100':': 58% to 63%, depending on your university.','src':"Newcastle's guide for a 2:2 from India"}
N21={'10':6.5,'100':65,'low':{'10':6,'100':60,'t':'less for some colleges'},'h10':': 6.0 to 6.5, depending on your university.','h100':': 60% to 65%, depending on your university.','src':"Newcastle's guide for a 2:1 from India"}
S('newcastle-university-business-school',short='Newcastle',site='https://www.ncl.ac.uk/business/',route='uk-rg',main='management',
 courses=[c('mba','MBA',0,'Master of Business Administration',dict(gpa=N21,eng=NE,note='Newcastle asks for a 2:1 honours degree, and lists these marks for students from India. It also looks at your work experience, and shows no number.',src='ncl.ac.uk, Dec 2026')),
  c('management','Management',1,'Management MSc',dict(gpa=N22,eng=NE,note='Newcastle asks for a 2:2 honours degree, and lists these marks for students from India.',src='ncl.ac.uk, Dec 2026')),
  c('finance','Finance',2,'Finance MSc'),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'Operations, Logistics and Supply Chain Management MSc',dict(gpa=N22,eng=NE,note='Newcastle asks for a 2:2 honours degree, and lists these marks for students from India.',src='ncl.ac.uk, Dec 2026')),
  'Business Analytics MSc','Artificial Intelligence in Business MSc','Digital Business MSc','Digital Marketing MSc','International Marketing MSc','International Business MSc','Accounting, Finance and Financial Analysis MSc','Accounting, Finance and Strategic Investment MSc','Banking and Finance MSc','Financial Analytics and Risk Management MSc','Economics MSc','Entrepreneurship and Innovation Management MSc','Human Resource Management MSc','Project Management MSc','Sustainability Management MSc'],
 aid=dict(s='Some for abroad',t="Newcastle has Vice-Chancellor's scholarships for master's students from abroad. The Excellence one closes on 8 June 2027."),
 dates=dict(intake='September 2027',url='https://www.ncl.ac.uk/postgraduate/degrees/5504f/',roll=('Ask us for the date','Newcastle does not show a closing date on its course page. Classes start in September 2027, so apply early to leave time for your visa.')))

BI={'10':8,'100':70,'low':{'10':7,'100':60,'t':'less for some colleges'},'h10':': 7.0 to 8.0, depending on your university.','h100':': 60% to 70%, depending on your university.','src':"Bayes's guide for a 2:1 from India"}
BY=dict(ielts=6.5,hard=1,note='Bayes also needs at least 6.0 in each IELTS part.')
S('bayes-business-school',short='Bayes',site='https://www.bayes.citystgeorges.ac.uk/',route='uk-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-time MBA',dict(gmat=dict(min=555),gmatOld=dict(min=600),greV=dict(min=156),greQ=dict(min=158),eng=dict(ielts=7,hard=1,note='Bayes also needs at least 6.5 in each IELTS part.'),work=dict(min=3),workNote='The class average is 6 years.',note='These are the lowest scores Bayes takes, in a GMAT or a GRE. It gives very few waivers.',src='bayes.citystgeorges.ac.uk, Dec 2026')),
  c('management','Management',1,'Management MSc',dict(gpa=BI,eng=BY,note='Bayes asks for a 2:1 degree, and lists these marks for students from India. You do not need work experience or a business degree.',src='bayes.citystgeorges.ac.uk, Dec 2026')),
  c('finance','Finance',2,'Finance MSc'),c('msba','Business Analytics',3,'Business Analytics MSc'),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'Digital Supply Chain Management MSc'),
  'Digital Marketing with AI MSc','Marketing Strategy and Consumer Insights MSc','Actuarial Science MSc','Actuarial Management MSc','Banking and International Finance MSc','Corporate Risk Management MSc','Energy, Trade and Finance MSc','Entrepreneurship MSc','Financial Technology and Innovation MSc','Insurance and Risk Management MSc','International Accounting and Finance MSc','International Business MSc','Management, Finance and Tech MSc','Quantitative Finance MSc','Real Estate MSc','Real Estate Investment MSc','Shipping, Trade and Finance MSc'],
 aid=dict(s='Based on merit',t='Bayes gives scholarships to talented students with strong career plans.'),
 dates=dict(intake='September 2027',url='https://www.bayes.citystgeorges.ac.uk/study/mba/full-time',rounds=['2026-09-27','2026-11-08','2027-01-10','2027-02-21','2027-04-04',('Round 6, advised if you need a visa','2027-05-09'),'2027-06-27']))

RE=dict(ielts=7,toefl=85,toeflNew=4.5,hard=1,note='Rady says strong TOEFL scores are above 100.')
S('uc-san-diego-rady',short='Rady',site='https://rady.ucsd.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.38),eng=RE,work=dict(avg=6),note='A GMAT or GRE is optional. The class average was a GMAT of 605 or a GRE total of 316. Rady does not say if that is the new or the older GMAT.',src='rady.ucsd.edu, Dec 2026')),
  c('finance','Finance',2,'Master of Quantitative Finance'),
  c('msba','Business Analytics',3,'MS in Business Analytics',dict(gpa=dict(avg4=3.4),eng=RE,workNote='40% of the class had full-time work experience.',note='A GMAT or GRE is optional. The average GRE total was 329, and the average IELTS was 7.4.',src='rady.ucsd.edu, Dec 2026')),
  'Master of Professional Accountancy','Part-Time MBA','Executive MBA','PhD'],
 career=jobs(62,'of the full-time MBA Class of 2026 took a job within 3 months',[['Technology','24%'],['Healthcare','18%'],['Consulting','16%']],'rady.ucsd.edu, Dec 2026'),
 aid=dict(s='Automatic',t='Rady looks at every applicant for a fellowship when it decides on admission. From abroad, apply by round 3 to be considered.'),
 dates=dict(intake='Fall 2027',url='https://rady.ucsd.edu/programs/mba/admissions/',rounds=['2026-10-01','2027-01-15',('Round 3, last for international','2027-04-01'),('Round 4, US only','2027-06-01')]))

FS=dict(ielts=7,toeflNew=5,hard=1,note='')
S('frankfurt-school-of-finance-management',short='Frankfurt School',site='https://www.frankfurt-school.de/en/home',route='de-daad',main='mim',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=FS,work=dict(min=3),note="The school likes a GMAT, GRE or Executive Assessment. You can also take its own test. From outside the EU, apply by 31 May 2027.",src='frankfurt-school.de, Dec 2026')),
  c('mim','Management',1,'Master in Management',dict(eng=FS,note="You need a GMAT or GRE, or the school's own test. It gives no minimum score. Your degree should be worth at least 180 ECTS credits.",src='frankfurt-school.de, Dec 2026')),
  c('finance','Finance',2,'Master of Finance',dict(eng=FS,note="You need a GMAT or GRE, or the school's own test. It gives no minimum score.",src='frankfurt-school.de, Dec 2026')),
  c('msba','Business Analytics',3),'Executive MBA'],
 career=jobs(92,'of the Master in Management Class of 2025 had a job within 3 months',[['Banking','32%'],['Consulting','17%'],['FinTech','9%']],'frankfurt-school.de, Dec 2026'),
 aid=dict(s='Part scholarships',t='Frankfurt School has several part scholarships for its MBA. For the masters, ask us which ones are open.'),
 dates=dict(intake='August 2027',url='https://www.frankfurt-school.de/en/study/master/master-in-management',rounds=[('Applications close','2027-06-30')]))

LE=dict(ielts=6.5,toefl=80,toeflNew=4,hard=1,note='Leeds likes a TOEFL of 100.')
S('colorado-boulder-leeds',short='Leeds Boulder',site='https://www.colorado.edu/business/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.33),gmat=dict(avg=541),eng=LE,work=dict(avg=5),note='These are averages of the Class of 2028, not minimums. The average GRE total was 310. You need a GMAT or GRE unless Leeds gives you a waiver.',src='colorado.edu, Dec 2026')),
  c('finance','Finance',2,'MS Finance',dict(eng=LE,note='A GMAT or GRE is optional.',src='colorado.edu, Dec 2026')),
  c('msba','Business Analytics',3,'MS Business Analytics',dict(eng=LE,note='A GMAT or GRE is optional. From abroad, apply by 3 February 2027.',src='colorado.edu, Dec 2026')),
  c('supply-chain','Supply Chain',5,'MS Supply Chain Analytics',dict(eng=LE,note='A GMAT or GRE is optional. From abroad, apply by 3 February 2027.',src='colorado.edu, Dec 2026')),
  'MS Real Estate','MS Accounting','MS Taxation','Evening MBA','Hybrid MBA','Executive MBA','PhD'],
 career=dict(s='73% got offers',big='73%',t='of full-time MBA graduates had a job offer within 3 months',by=[],src='colorado.edu, Dec 2026'),
 dates=dict(intake='July 2027',url='https://www.colorado.edu/business/mba/mba-application-process',rounds=['2026-10-05','2026-11-30','2027-02-01',('Last date for international','2027-03-03'),('Last date, US only','2027-06-01')]))

S('georgia-tech-scheller',short='Scheller',site='https://www.scheller.gatech.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-time MBA',dict(gpa=dict(avg4=3.33),greV=dict(avg=158),greQ=dict(avg=156),eng=dict(ielts=7,toefl=95,toeflNew=5,hard=1,note=''),work=dict(avg=6),note='These are averages of the Class of 2028. The average GMAT was 640, and Scheller does not say if that is the new or the older test. You can also ask to apply without a score.',src='scheller.gatech.edu, Dec 2026')),
  c('finance','Finance',2),'MS Major in Management','Evening MBA','Executive MBA','PhD'],
 career=jobs(91,'of the MBA Class of 2026 had a job within 3 months',[],'scheller.gatech.edu, Dec 2026'),
 aid=dict(s='Apply in round 1 or 2',t='Scheller looks at every application for merit funding. Most of it goes to those who apply in round 1 or 2.'),
 dates=dict(intake='Fall 2027',url='https://www.scheller.gatech.edu/explore-programs/mba-programs/full-time-mba/admissions/index.html',rounds=['2026-10-05',('Round 2, advised for international','2027-01-08'),'2027-03-05','2027-04-30']))

GW=dict(ielts=6,toefl=80,hard=1,note='GW also needs at least 5.0 in each IELTS part.')
S('george-washington',short='GW Business',site='https://business.gwu.edu/',route='us-direct',main='msba',
 courses=[c('mba','MBA',0,'Global MBA',dict(eng=GW,note='The full-time Global MBA is not taking applications for Fall 2027. GW points to its Flex MBA for now. Ask us which option works with a student visa.',src='business.gwu.edu and bulletin.gwu.edu, Dec 2026')),
  c('management','Management',1,'MS in Management'),c('finance','Finance',2,'MS in Finance'),
  c('msba','Business Analytics',3,'MS in Business Analytics',dict(eng=GW,note='No GMAT or GRE is needed, and there is no minimum grade. You can send a score if it makes you stronger. About 75% to 80% of the students come from outside the US.',src='business.gwu.edu and bulletin.gwu.edu, Dec 2026')),
  'MS in AI for Business','MS in Applied Finance','MS in Information Systems Technology','MS in Interdisciplinary Business Studies','MS in International Business','MS in Marketing','MS in Project Management','MS in Sport Management','MS in Tourism, Hospitality, and Event Management','Master of Accountancy','Master of Human Resource Management','Flex MBA','Online MBA'],
 aid=dict(s='Apply early',t='GW tells students who want financial help, and students who need a visa, to apply early.'),
 dates=dict(intake='Fall 2027',url='https://business.gwu.edu/admissions/masters-application-guide',rounds=[('Applications close','2027-01-15')]))

S('georgia-terry',short='Terry',site='https://www.terry.uga.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.54),eng=dict(ielts=7,toefl=100,toeflNew=5,hard=1,note=''),work=dict(avg=5),note='Terry asks for at least 3.0 out of 4. The class average was a GRE total of 315 or a GMAT of 616. Only 12% sent a GMAT, and Terry does not say if that is the new or the older test.',src='terry.uga.edu, Dec 2026')),
  c('msba','Business Analytics',3,'MS in Business Analytics',dict(eng=dict(ielts=6.5,toefl=80,toeflNew=4.5,hard=1,note='You also need at least 6.0 in each IELTS part.'),note='You need a GMAT or GRE unless you qualify for a waiver, for example with 3.3 out of 4 and good marks in calculus and statistics. From abroad, apply by 15 February 2027.',src='terry.uga.edu and grad.uga.edu, Dec 2026')),
  c('marketing','Marketing',4,'Master of Marketing Research'),
  'Master of Accountancy','MS in Business and Artificial Intelligence (online)','Professional MBA','Online MBA','Executive MBA'],
 career=jobs(89,'of the full-time MBA Class of 2026 had a job within 3 months',[],'terry.uga.edu, Dec 2026'),
 aid=dict(s='Apply by 10 Mar',t='Terry advises you to apply by round 3, 10 March 2027, to be considered for merit scholarships and assistant jobs.'),
 dates=dict(intake='Fall 2027',url='https://www.terry.uga.edu/mba/fulltime/admissions/',tz=ET,rounds=['2026-10-10 23:59',('Round 2, advised for international','2027-01-10 23:59'),('Round 3, last for international','2027-03-10 23:59'),('Round 4, US only','2027-05-10 23:59')]))

BL='BBS asks for a B2 level of English. An IELTS, TOEFL or Cambridge certificate at that level saves you its own English test.'
BM="You need a bachelor's degree. BBS picks students with an online test and an interview in English."
S('bologna-university-business-school',short='BBS Bologna',site='https://www.bbs.unibo.it/en/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'Global MBA',dict(work=dict(min=3),engNote=BL,note="You need a bachelor's degree. A GMAT of 550 or more saves you the school's own aptitude test. BBS does not say if that is the new or the older GMAT.",src='bbs.unibo.it, Dec 2026')),
  c('management','Management',1,'Master in Business Management',dict(engNote=BL,note=BM,src='bbs.unibo.it, Dec 2026')),
  c('finance','Finance',2,'Master in Finance'),
  c('msba','Business Analytics',3,'Master in Data Science and Business Analytics',dict(engNote=BL,note=BM,src='bbs.unibo.it, Dec 2026')),
  c('marketing','Marketing',4,'Master in Marketing Management'),c('supply-chain','Supply Chain',5),
  'Artificial Intelligence for Management','Digital Marketing and Communication','HR and Organization','Entrepreneurial Finance','Finance and Artificial Intelligence','Sustainability Management (part-time)'],
 aid=dict(s='Based on merit',t='BBS has part and full scholarships for its MBA, open to any nationality. It decides by your results in the second part of the selection.'),
 dates=dict(intake='September 2027',url='https://www.bbs.unibo.it/en/global-mba/mba-sustainability-and-innovation/',roll=('Four rounds in 2027','BBS opens applications for 2027/28 in December 2026. It picks MBA students in four rounds between February and July 2027, and has not shown the exact dates yet.')))

S('illinois-gies',short='Gies',site='https://giesbusiness.illinois.edu/',route='us-direct',main='finance',
 courses=[c('finance','Finance',2,'MS in Finance',dict(eng=dict(ielts=7.5,toefl=103,toeflNew=5,hard=1,note='With at least 6.5 in IELTS or 79 in TOEFL you can still get in, with extra English steps.'),note='A GMAT or GRE is optional. Gies advises one if you studied little maths or your marks are lower.',src='giesbusiness.illinois.edu, Dec 2026')),
  'MS in Accounting','MS in Business Analytics','MS in Financial Engineering','MS in Management','MS in Technology Management','Online MBA (iMBA)'],
 aid=dict(s='Small, by merit',t='Gies looks at every finance student for its scholarships, which are based on merit. There are only a few.'),
 dates=dict(intake='Fall 2027',url='https://giesbusiness.illinois.edu/msf/admissions',rounds=['2026-10-28','2027-01-13','2027-03-31',('Round 4, last for international','2027-05-05'),('Round 5, US only','2027-06-09')]))

S('nanyang-ntu-singapore',short='Nanyang NTU',site='https://www.ntu.edu.sg/business',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'Nanyang MBA',dict(eng=dict(ielts=6.5,toefl=100,hard=1,note=''),work=dict(min=2),note='You need a GMAT or GRE. NTU looks for a GMAT above 600 or an equal GRE. It does not say if that is the new or the older GMAT.',src='ntu.edu.sg, Dec 2026')),
  'MSc Finance','MSc Business Analytics','MSc Marketing Science','MSc Financial Engineering','MSc Accountancy','MSc Actuarial and Risk Analytics','Master in Management','Master in Healthcare Management','Nanyang Fellows MBA','Nanyang Professional MBA','Nanyang Executive MBA'],
 aid=dict(s='Apply separately',t='NTU has several MBA scholarships. Each has its own rules and date, and results usually come after the admission offer.'),
 dates=dict(intake='July 2027',url='https://www.ntu.edu.sg/business/admissions/graduate-studies/nanyang-mba/admissions',rounds=['2026-11-01','2027-01-31','2027-03-31']))

HE="HEC Montréal needs an English test unless you studied in English. Ask us for the exact score."
S('hec-montreal',short='HEC Montréal',site='https://www.hec.ca/en/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'1-year MBA',dict(work=dict(min=3),workNote='Internships do not count.',eng=dict(ielts=6,toefl=72,toeflNew=4,hard=1,note=''),note='You need a GMAT, GRE or TAGE MAGE, and a degree of at least 90 credits. The school gives no minimum score.',src='hec.ca, Dec 2026')),
  c('management','Management',1),c('finance','Finance',2,'MSc Finance'),c('msba','Business Analytics',3,'MSc Data Science and Business Analytics'),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'MSc Operations and Supply Chain Management',dict(engNote=HE,note='A GMAT, GRE or TAGE MAGE is optional but strongly advised. From abroad, apply by 1 February for the fall term.',src='hec.ca, Dec 2026')),
  'MSc Applied Financial Economics','MSc Financial Engineering','MSc International Business','MSc User Experience','Master of Management in International Arts Management'],
 dates=dict(intake='September 2027',url='https://www.hec.ca/en/programs/mba',rounds=['2026-11-15','2027-01-15',('Round 3, last for international','2027-03-15'),('Round 4, Canadians only','2027-05-15')]))

S('california-davis',short='UC Davis',site='https://gsm.ucdavis.edu/',route='us-direct',main='msba',
 courses=[c('msba','Business Analytics',3,'MS in Business Analytics',dict(gpa=dict(avg4=3.3),eng=dict(ielts=7.5,toefl=105,toeflNew=5.5,hard=1,note=''),work=dict(avg=3),note='UC Davis does not look at GMAT or GRE scores for admission or scholarships.',src='gsm.ucdavis.edu, Dec 2026')),
  'Full-Time MBA','Flex MBA','Online MBA','Master of Management','Master of Professional Accountancy'],
 aid=dict(s='Automatic',t='UC Davis looks at every applicant for merit scholarships. Apply by round 3 for the best chance.'),
 dates=dict(intake='August 2027',url='https://gsm.ucdavis.edu/master-science-business-analytics/admissions',tz='America/Los_Angeles',rounds=[('Round 1','2026-11-15 23:59'),('Round 2','2027-01-15 23:59'),('Round 3, advised for international','2027-03-15 23:59'),('Round 4','2027-05-15 23:59')]))

IE=dict(ielts=6.5,toefl=85,hard=1,note='With an IELTS of 6.0 or a TOEFL of 75 you may still be considered.')
S('ieseg-school-of-management',short='IÉSEG',site='https://www.ieseg.fr/en/',route='gen-pg',main='mim',
 courses=[c('mba','MBA',0,'Global MBA',dict(eng=IE,note='A GMAT or GRE is optional. Apply by 30 June 2027 for September.',src='ieseg.fr, Dec 2026')),
  c('mim','Management',1,'Master in Management, Grande École',dict(eng=dict(ielts=6.5,toefl=85,hard=1,note=''),note="You need a bachelor's degree in management or business with strong marks. A GMAT or GRE is optional.",src='ieseg.fr, Dec 2026')),
  c('finance','Finance',2,'Master in Finance'),c('msba','Business Analytics',3,'Master in AI and Data Analytics for Business'),
  c('marketing','Marketing',4,'Master in Digital Marketing and Customer Experience Management'),
  'Master in International Business','Master in Fashion Management','Master in Strategy and Digital Transformation','Master in International Accounting, Audit and Control','Master in Business Analysis and Consulting','Master in Cybersecurity Management','Master in Management for Sustainability','Master in Change Leadership and Organizational Transformation'],
 career=dict(s='92% got jobs',big='92%',t='of the 2025 graduates with a job found it before leaving or within 4 months',by=[['Management and finance','28%'],['Sales','18%'],['Marketing','14%']],src='ieseg.fr, Dec 2026'),
 aid=dict(s='No extra form',t='IÉSEG decides on scholarships together with your admission. It looks at your marks, your profile and how early you apply.'),
 dates=dict(intake='September 2027',url='https://www.ieseg.fr/en/programs/grande-ecole-program/admission/',name='Session',rounds=['2026-11-01','2026-12-01','2027-01-01','2027-02-01','2027-03-01','2027-04-01','2027-05-01','2027-06-01','2027-06-15']))

WE=dict(ielts=7,toefl=100,toeflNew=5,hard=1,note='')
WT=dict(eng=WE,note='A GMAT or GRE is not needed, but a score can improve your chances.',src='whitman.syracuse.edu, Dec 2026')
S('syracuse-whitman',short='Whitman',site='https://whitman.syracuse.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-time MBA',dict(gpa=dict(avg4=3.68),gmat=dict(avg=615),gmatOld=dict(avg=650),greV=dict(avg=155),greQ=dict(avg=165),eng=WE,work=dict(avg=4),note='These are class averages. Whitman advises at least 3.0 out of 4 and a GMAT of 565 (or 600 on the older test). A test is strongly advised, not a must.',src='whitman.syracuse.edu, Dec 2026')),
  c('finance','Finance',2,'MS in Finance',WT),c('msba','Business Analytics',3,'MS in Business Analytics',WT),c('marketing','Marketing',4,'MS in Marketing',WT),c('supply-chain','Supply Chain',5,'MS in Supply Chain Management',WT),
  'MS in Professional Accounting','MS in Entrepreneurship and Emerging Enterprises','MS in Real Estate','MS in Sustainable Organizations and Policy','Online MBA'],
 career=jobs(81,'of MBA graduates had a job within 3 months, as a 5-year average',[],'whitman.syracuse.edu, Dec 2026'),
 aid=dict(s='Based on merit',t='Whitman gives scholarships based on merit. A good GMAT or GRE score improves your chances.'),
 dates=dict(intake='Fall 2027',url='https://whitman.syracuse.edu/graduate-programs/full-time-mba-program/mba-application-requirements',tz=ET,rounds=[('Priority','2026-11-15 23:59'),('Early, advised for international','2027-01-15 23:59'),('Regular','2027-03-15 23:59'),('Final','2027-04-15 23:59')]))

RB=dict(gpa={'10':6,'100':60,'h10':': at least 6.0. Some universities and courses need more.','h100':': at least 60%. Some universities and courses need more.','src':"Bristol's guide for India"},eng=dict(ielts=7,toefl=95,toeflNew=5,hard=1,note='Bristol also needs at least 6.5 in each IELTS part.'),note='Bristol asks for a 2:1 degree or equal, in any subject.',src='bristol.ac.uk, Dec 2026')
S('university-of-bristol-business-school',short='Bristol',site='https://www.bristol.ac.uk/business-school/',route='uk-rg',main='management',
 courses=[c('management','Management',1,'MSc Management',RB),c('finance','Finance',2),c('msba','Business Analytics',3,'MSc Business Analytics'),c('marketing','Marketing',4,'MSc Marketing'),
  c('supply-chain','Supply Chain',5,'MSc Global Operations and Supply Chain Management',RB),
  'MSc Management (International Business)'],
 aid=dict(s='One for India',t='Bristol has an India Excellence Scholarship. You need marks equal to a UK first class, and you must apply for your course before 30 June 2027.'),
 dates=dict(intake='September 2027',url='https://www.bristol.ac.uk/study/postgraduate/taught/msc-management/',rounds=[('If you apply from outside the UK','2027-08-12'),('If you live in the UK','2027-09-09')]))

DE=dict(ielts=6.5,toefl=92,toeflNew=4.5,hard=1,note='DCU also needs 6.5 in IELTS writing and speaking, and 6.0 in the other parts.')
S('dublin-city-university-business-school',short='DCU',site='https://business.dcu.ie/',route='ie-pg',main='management',
 courses=[c('management','Management',1,'MSc in Management (Business)',dict(eng=DE,note='DCU asks for a 2:1 honours degree in a subject other than business. It may still take a 2:2.',src='business.dcu.ie and dcu.ie, Dec 2026')),
  c('finance','Finance',2,'MSc in Finance',dict(eng=DE,note='DCU asks for a 2:1 honours degree in business, or in a subject such as engineering, physics, maths or computer science.',src='business.dcu.ie and dcu.ie, Dec 2026')),
  c('marketing','Marketing',4,'MSc in Digital Marketing',dict(eng=DE,note='DCU asks for a 2:1 honours degree in business, or in a subject such as journalism or media.',src='business.dcu.ie and dcu.ie, Dec 2026')),
  c('supply-chain','Supply Chain',5,'MSc in Management (Operations and Supply Chain)',dict(eng=DE,note='DCU asks for a 2:1 honours degree in any subject, with good number skills. It may still take a 2:2.',src='business.dcu.ie and dcu.ie, Dec 2026')),
  'Full-time MBA','MSc in Business Analytics','MSc in Management (Strategy)','MSc Global Management (Digital Disruption)','MSc in Accounting','MSc in International Accounting and Business','MSc in Aviation Leadership','MSc in Behavioural Science for Innovation and Design','MSc in Human Resource Management','MSc in Quantitative Economics','MSc in Work and Organisational Psychology'],
 aid=dict(s='One for marketing',t='The John Thompson Scholarship supports one student on the MSc in Digital Marketing each year.'),
 dates=dict(intake='September 2027',url='https://business.dcu.ie/course/management-business/',rounds=[('If you are from outside the EU','2027-07-01'),('If you are from the EU','2027-07-31')]))
