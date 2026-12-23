# Batch 10: QS order 181-200. Facts read on the schools' own pages 24 Dec 2026.
# fit: r=[lo,hi] middle 80% | avg (m='median' when it is one) | min = advised or required. No fees, salaries or award amounts.
# dates: rounds with a full date, or roll=(short line, sentence) when the school gives no fixed or no dated deadline.
READ='2026-12-24'
C=[]
def S(slug,**k):C.append((slug,k))
def c(id,n,q=None,full=None,fit=None):return dict(id=id,n=n,q=q,full=full,fit=fit)
def offers(y,p,by,src,when='within 3 months'):return dict(s=f'{round(float(p))}% got offers',big=f'{p}%',t=f'of job seekers in the Class of {y} had an offer {when}',by=by,src=src)
def jobs(p,t,by,src):return dict(s=f'{round(float(p))}% got jobs',big=f'{p}%',t=t,by=by,src=src)


CL=dict(ielts=6,hard=1,note='')
S('clermont-school-of-business',short='Clermont',site='https://www.clermont-sb.fr/en/',route='gen-pg',main='supply-chain',
 courses=[c('mim','Management',1,'Master in Management',dict(eng=CL,note="You need a bachelor's degree of 3 years.",src='clermont-sb.fr, Dec 2026')),
  c('finance','Finance',2),c('msba','Business Analytics',3),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'MSc Procurement & Supply Chain Management',dict(eng=CL,note='You need a 4-year degree, or a 3-year degree and the first year of a master\'s. There is an online interview.',src='clermont-sb.fr, Dec 2026')),
  'Master in International Management','Master in International Business'],
 career=jobs(87.5,'of supply chain graduates from the Class of 2024 had a job after 6 months',[],'clermont-sb.fr, Dec 2026'),
 dates=dict(intake='September 2027',url='https://www.clermont-sb.fr/en/application-process/',roll=('Ask us for the date','Clermont does not show a closing date on its application page. Please ask us before you plan.')))

KL=dict(ielts=6.5,toefl=90,toeflNew=4.5,hard=1,note='')
KN='With a degree from India you also need an APS certificate, and business and engineering graduates must take the dMAT test for it. KLU asks for at least four business courses in your degree.'
S('kuhne-logistics-university',short='KLU',site='https://www.klu.org/',route='de-daad',main='supply-chain',
 courses=[c('management','Management',1,'MSc International Management',dict(eng=KL,note=KN,src='klu.org, Dec 2026')),
  c('supply-chain','Supply Chain',5,'MSc Global Logistics & Supply Chain Management',dict(eng=KL,note=KN,src='klu.org, Dec 2026')),
  'MBA in Leadership and Supply Chain Management (part-time)'],
 aid=dict(s='A limited number',t='KLU gives a small number of scholarships based on merit and need, and some for top athletes.'),
 dates=dict(intake='September 2027',url='https://www.klu.org/programs/master-programs/master-in-global-logistics-and-supply-chain-management/campus-germany',rounds=[('Early bird ends','2027-02-15'),('Last date if you need a visa','2027-05-31'),('EU students only','2027-07-15')]))

S('university-of-connecticut-school-of-business',short='UConn',site='https://www.business.uconn.edu/',route='us-direct',main='msba',
 courses=[c('management','Management',1),c('finance','Finance',2,'MS in Financial and Enterprise Risk Management'),
  c('msba','Business Analytics',3,'MS in Business Analytics and Project Management',dict(eng=dict(ielts=6.5,toefl=79,toeflNew=4.5,hard=1,note=''),note='A GMAT or GRE is optional. UConn asks for at least 3.0 out of 4 in your last two years, a 4-year degree, and one statistics or calculus course.',src='business.uconn.edu, Dec 2026')),
  'MS in Supply Chain Management','MS in Accounting','MS in Human Resource Management','MS in Social Responsibility and Impact in Business','One-Year MBA','Flex MBA','Online MBA'],
 dates=dict(intake='Fall 2027',url='https://grad.business.uconn.edu/instructions/deadlines/',rounds=[('Last date for fall','2027-07-28')]))

NG={'100':55,'h100':': at least 55% overall.','src':"Edinburgh Napier's guide for India"}
NE=dict(ielts=6,hard=1,note='Napier also needs at least 5.5 in each IELTS part.')
S('edinburgh-napier-university-the-business-school',short='Napier',site='https://www.napier.ac.uk/',route='uk-direct',main='supply-chain',
 courses=[c('management','Management',1,'MSc International Business Management',dict(gpa=NG,eng=NE,note='Napier asks for a 2:2 honours degree.',src='napier.ac.uk, Dec 2026')),
  c('finance','Finance',2),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'MSc Global Logistics and Supply Chain Analytics',dict(gpa=NG,eng=NE,note='Napier asks for a 2:2 honours degree in any subject.',src='napier.ac.uk, Dec 2026')),
  'MSc International Human Resource Management','MSc Business Management'],
 aid=dict(s='Ask about it',t='Napier has a number of bursaries and scholarships. Ask us what is open for students from India.'),
 dates=dict(intake='September 2027',url='https://www.napier.ac.uk/courses/msc-global-logistics-and-supply-chain-analytics-postgraduate-fulltime',roll=('Ask us for the date','Napier shows no closing date on its course pages. This course starts in January and September, so apply early for your visa.')))

S('babson-olin',short='Babson',site='https://www.babson.edu/',route='us-direct',main='finance',
 courses=[c('finance','Finance',2,'MS in Finance',dict(gpa=dict(avg4=3.45),eng=dict(ielts=7.5,toefl=100,note='These are the lowest scores Babson advises.'),work=dict(avg=1),note='A GMAT or GRE is optional for 2027, but you need one for the Academic Excellence Award. The averages are for the 2026 class.',src='babson.edu, Dec 2026')),
  'One-Year MBA','Two-Year MBA'],
 career=dict(s='93% got jobs',big='93%',t='of finance graduates in 2025 who looked for work accepted a job within 6 months',by=[],src='babson.edu, Dec 2026'),
 aid=dict(s='Based on merit',t='Babson gives full-time merit awards for leadership and good marks. One award needs a GMAT or GRE score.'),
 dates=dict(intake='Fall 2027',url='https://www.babson.edu/graduate/admissions/how-to-apply/deadlines/',rounds=['2026-11-01','2027-01-11',('Round 3, best for international','2027-03-29'),'2027-05-01','2027-06-10']))

S('university-of-cologne',short='Cologne',site='https://wiso.uni-koeln.de/en/',route='de-daad',main='msba',
 courses=[c('msba','Business Analytics',3,'MSc Business Analytics and Econometrics',dict(eng=dict(ielts=5.5,toefl=72,toeflNew=4,hard=1,note='You do not need a test if your degree was fully in English.'),note='You need 30 ECTS credits in business or economics, and 24 in statistics, maths or IT. Places go by points, mostly for your marks. A GMAT is optional and adds points.',src='wiso.uni-koeln.de, Dec 2026')),
  'MSc Information Systems'],
 dates=dict(intake='October 2027',url='https://wiso.uni-koeln.de/en/studies/application/master/master-business-analytics-and-econometrics',rounds=[("Double master's",'2027-05-15'),("Regular master's",'2027-06-15')]))

S('uq-business-school',short='UQ',site='https://business.uq.edu.au/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'Master of Business Administration',dict(gmatOld=dict(min=550),eng=dict(ielts=6.5,hard=1,note='UQ also needs at least 6.0 in each IELTS part.'),work=dict(min=4),workNote='Two of these years should be in a role where you managed people or projects.',note="You need a bachelor's degree in any subject, with 4.5 on UQ's own scale of 7.",src='study.uq.edu.au, Dec 2026')),
  'Master of Business'],
 dates=dict(intake='July 2027',url='https://study.uq.edu.au/study-options/programs/master-business-administration-5770',rounds=[('For the 26 July start','2027-04-30')]))

S('alberta-school-of-business',short='Alberta',site='https://www.ualberta.ca/en/business/',route='gen-pg',main='finance',
 courses=[c('mba','MBA',0,'Full Time MBA',dict(eng=dict(ielts=7,toefl=100,toeflNew=5,hard=1,note='Alberta also needs at least 6.0 in each IELTS part.'),work=dict(min=2),workNote='The class average is 5 years.',note='A GMAT or GRE is not needed. Alberta asks for at least 3.0 out of 4 over your last two years.',src='ualberta.ca, Dec 2026')),
  c('finance','Finance',2),'Fast Track MBA','Executive MBA'],
 dates=dict(intake='September 2027',url='https://www.ualberta.ca/en/business/programs/mba/admissions/deadlines.html',rounds=[('MBA, for international','2027-03-01')]))

S('hawaii-manoa-shidler',short='Shidler',site='https://shidler.hawaii.edu/',route='us-direct',main='marketing',
 courses=[c('mba','MBA',0),
  c('marketing','Marketing',4,'MS in Marketing Management',dict(eng=dict(ielts=6,toefl=61,hard=1,note='This is the lowest score for the whole university. A course can ask for more.'),note='A GMAT or GRE is not needed, but it is advised. Shidler asks for at least 3.0 out of 4. The course is full time and takes one year.',src='hawaii.edu, Dec 2026'))],
 aid=dict(s='By 1 March',t='Apply by 1 March if you want to be looked at for a scholarship.'),
 dates=dict(intake='Fall 2027',url='https://shidler.hawaii.edu/ms/marketing',rounds=[('For international','2027-03-01'),('Regular date','2027-05-01')]))

LV={'4':2.5,'10':5.5,'100':55,'h10':': at least 5.5.','h100':': at least 55%.','src':"Liverpool's guide for India"}
LL=dict(ielts=6.5,hard=1,note='Liverpool also needs at least 6.0 in each IELTS part.')
S('liverpool-management-school',short='Liverpool',site='https://www.liverpool.ac.uk/management/',route='uk-rg',main='msba',
 courses=[c('mba','MBA',0),c('management','Management',1,'Master in Management',dict(gpa=LV,eng=LL,note='Liverpool asks for a 2:2 honours degree in any subject.',src='liverpool.ac.uk, Dec 2026')),
  c('finance','Finance',2,'Finance MSc'),
  c('msba','Business Analytics',3,'Business Analytics and Big Data MSc',dict(gpa=LV,eng=LL,note='Liverpool asks for a 2:2 honours degree in maths, physics, computing, engineering, management or a close subject.',src='liverpool.ac.uk, Dec 2026')),
  'International Business MSc','Sustainable Business MSc','Sports Business and Analytics MSc'],
 aid=dict(s='For abroad',t='Liverpool has scholarships and bursaries for students from abroad. The list changes, so ask us what is open.'),
 dates=dict(intake='September 2027',url='https://www.liverpool.ac.uk/postgraduate-taught/applying/online/',rounds=[('For international','2027-08-23'),('For UK students','2027-09-17')]))

PT=dict(eng=dict(ielts=6.5,toefl=80,hard=1,note=''),note='A GMAT of 600 and 3.0 out of 4 are called competitive. Some new graduates with good marks can skip the GMAT.',src='business.pitt.edu, Dec 2026')
S('pittsburgh-katz',short='Katz',site='https://www.business.pitt.edu/',route='us-direct',main='marketing',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=dict(ielts=6.5,toefl=80,toeflNew=4,hard=1,note='Katz advises more: 7.0 in IELTS or 100 in TOEFL.'),workNote='Katz likes 2 years of work, but does not demand it for the full-time MBA.',note='A GMAT or GRE is optional. Send one if you have less than 3.25 out of 4.',src='business.pitt.edu, Dec 2026')),
  c('finance','Finance',2,'MS Finance',PT),c('marketing','Marketing',4,'MS Marketing Science',PT),
  'MS with Business Analytics','MS Management','MS Management Information Systems','MS Supply Chain Management','MS Accounting'],
 dates=dict(intake='Fall 2027',url='https://www.business.pitt.edu/master-of-science/master-of-science-programs-admissions/',rounds=['2026-11-01','2027-01-01','2027-03-01',('Round 4, last for international','2027-05-01'),('Final, US only','2027-07-01')]))

LT=dict(engNote='You need an English test such as IELTS. Ask us for the exact score.',note="You need a bachelor's degree equal to an Australian one. Ask us which marks you need from India.",src='latrobe.edu.au, Dec 2026')
S('la-trobe-business-school',short='La Trobe',site='https://www.latrobe.edu.au/',route='gen-pg',main='marketing',
 courses=[c('mba','MBA',0),c('msba','Business Analytics',3,fit=LT),c('marketing','Marketing',4,fit=LT)],
 dates=dict(intake='July 2027',url='https://www.latrobe.edu.au/international/applying/how-to-apply/postgraduate',roll=('Open all year','La Trobe looks at applications as they come in and shows no closing date on this page. Ask us for the 2027 start dates.')))

S('clemson-university',short='Clemson',site='https://www.clemson.edu/business/',route='us-direct',main='marketing',
 courses=[c('mba','MBA',0,'MBA',dict(engNote='You need a TOEFL or Duolingo test. Ask us for the exact score.',note='A GMAT is optional. For fall, students from abroad apply by 15 April. Your marks need a check by an approved agency.',src='clemson.edu, Dec 2026')),
  c('marketing','Marketing',4,'MS in Marketing',dict(eng=dict(ielts=6.5,toeflNew=4,hard=1,note='This is the lowest score for the whole graduate school.'),note='A GMAT or GRE is optional.',src='clemson.edu, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://www.clemson.edu/business/departments/marketing/graduate/admissions.html',roll=('Best by 31 December','Clemson gives full consideration to marketing applications sent by 31 December 2026. After that it keeps looking until the class is full.')))

S('institut-mines-telecom-business-school',short='IMT-BS',site='https://www.imt-bs.eu/en/',route='gen-pg',main='management',
 courses=[c('management','Management',1,'Integrated Master in Management',dict(engNote='You need a TOEFL, TOEIC or IELTS. For the English track you should be at B2 level.',note="With a 3-year bachelor's degree you can join in year 2. There is an English test and an interview.",src='imt-bs.eu, Dec 2026')),
  'MSc Supply chain management','MSc Digital and sustainable finance','MSc Data Management & Digital Transformation'],
 dates=dict(intake='September 2027',url='https://www.imt-bs.eu/en/admissions/join-our-programs/admission-integrated-master-management/',roll=('Ask us for the date','The school does not show a 2027 closing date for its Master in Management yet. Its MSc courses start in January, and that round closed on 10 November 2026.')))

GM=dict(eng=dict(ielts=7,toefl=88,hard=1,note='Costello also needs at least 6.5 in each IELTS part, or 20 in each TOEFL part.'),src='business.gmu.edu, Dec 2026')
S('donald-g-costello-school-of-business-george-mason-university',short='Costello',site='https://business.gmu.edu/',route='us-direct',main='msba',
 courses=[c('management','Management',1,'MS in Management',{**GM,'note':'A GMAT or GRE is optional. If you send one, aim for 565 on the GMAT Focus or 313 on the GRE.'}),
  c('finance','Finance',2,'MS in Finance',{**GM,'note':'A GMAT or GRE is optional. If you send one, aim for 565 on the GMAT Focus or 313 on the GRE.'}),
  c('msba','Business Analytics',3,'MS in Business Analytics',{**GM,'workNote':'You do not need work experience.','note':'A GMAT or GRE is optional. You do a short statistics course before you start. Pick the in-person course if you need a student visa.'}),
  'MS in Accounting','MS in Real Estate Development','Flex MBA','Online MBA'],
 aid=dict(s='By 1 February',t='Costello looks first at those who apply by 1 February when it gives scholarships.'),
 dates=dict(intake='Fall 2027',url='https://business.gmu.edu/programs/graduate/admissions',rounds=[('Scholarship priority','2027-02-01'),('Last date for international','2027-05-01'),('Final, US only','2027-08-01')]))

RB=dict(ielts=7.5,toefl=101,toeflNew=5,note='Some students can qualify with 6.5 in IELTS or 90 in TOEFL. Ask us if you are one of them.')
S('georgia-state-robinson',short='Robinson',site='https://robinson.gsu.edu/',route='us-direct',main='marketing',
 courses=[c('management','Management',1),c('finance','Finance',2),c('msba','Business Analytics',3,'MS in Data Science and Analytics'),
  c('marketing','Marketing',4,'MS in Marketing',dict(eng=RB,note='A GMAT or GRE is not needed, but it can help you get a scholarship. A 3-year degree needs a check by an approved agency.',src='robinson.gsu.edu, Dec 2026')),
  'Master of International Business','MS in Information Systems','MS in Artificial Intelligence and Business Transformation','Flex MBA'],
 aid=dict(s='Apply early',t='If you apply by 25 January you get priority for a graduate assistant job.'),
 dates=dict(intake='Fall 2027',url='https://robinson.gsu.edu/admissions/graduate-admissions/deadlines/',rounds=['2026-10-26','2027-01-25',('Round 3, last for international','2027-03-15'),('Round 4, US only','2027-05-10'),('Round 5, US only','2027-07-12')]))

S('uc-davis',short='UC Davis',site='https://gsm.ucdavis.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.5),eng=dict(ielts=7.5,toefl=105,toeflNew=5.5,hard=1,note=''),work=dict(avg=5),note='UC Davis does not look at GMAT or GRE scores. The averages are for the class that started in 2025.',src='gsm.ucdavis.edu, Dec 2026')),
  'Master of Management','MS in Business Analytics','Master of Professional Accountancy'],
 career=offers(2025,85,[],'gsm.ucdavis.edu, only those who can work in the US, Dec 2026'),
 dates=dict(intake='Fall 2027',url='https://gsm.ucdavis.edu/full-time-mba/admissions',rounds=[('Round 2','2027-01-07'),('Round 3, best for international','2027-03-04'),('Round 4','2027-05-13'),('Round 5','2027-07-08')]))

S('mcmaster-degroote',short='DeGroote',site='https://degroote.mcmaster.ca/',route='gen-pg',main='finance',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=dict(ielts=7,toefl=100,hard=1,note=''),work=dict(min=2),workNote='The MBA with Co-op needs no work experience.',note='You need a GMAT or GRE, and some waivers are given. DeGroote advises a B average over your last two years.',src='degroote.mcmaster.ca, Dec 2026')),
  c('finance','Finance',2,'Master of Finance',dict(gmat=dict(min=555),gmatOld=dict(min=600),eng=dict(ielts=6.5,toefl=92,hard=1,note='You do not need a test if your whole degree was in English.'),workNote='You do not need work experience.',note='You need a 4-year degree with a B+ average, and courses in finance or economics, maths and statistics. Some maths courses can count instead of the GMAT.',src='degroote.mcmaster.ca, Dec 2026')),
  'Accelerated MBA','Blended Learning Part-Time MBA'],
 dates=dict(intake='September 2027',url='https://mfin.degroote.mcmaster.ca/admissions/',rounds=['2026-10-15','2026-11-25',('Round 3, last for international','2027-03-14'),('Round 4, Canada only','2027-05-31')]))

HA=dict(ielts=7,toefl=97,toeflNew=5,hard=1,note='Haskayne also needs at least 6.0 in each IELTS part, or 20 in each TOEFL part.')
S('haskayne-school-of-business',short='Haskayne',site='https://haskayne.ucalgary.ca/',route='gen-pg',main='management',
 courses=[c('mba','MBA',0,'Full-time MBA',dict(gmat=dict(min=515),gmatOld=dict(min=550),eng=HA,work=dict(min=2),note='You need a 4-year degree and at least 3.0 out of 4. The GMAT score is advised, and some waivers are given.',src='haskayne.ucalgary.ca, Dec 2026')),
  c('management','Management',1,'Master of Management',dict(eng=HA,workNote='You must have less than 3 years of full-time work.',note='This course is for people with a 4-year degree that is not in business. With more than 3.0 out of 4 you do not need a GMAT.',src='haskayne.ucalgary.ca, Dec 2026')),
  'Flexible MBA','Executive MBA'],
 aid=dict(s='Apply early',t='Haskayne gives scholarships as applications come in, so those who apply early have more to win.'),
 dates=dict(intake='Fall 2027',url='https://haskayne.ucalgary.ca/future-students/mba-programs/full-time-mba/admissions',rounds=[('For international','2027-03-01'),('Canada only','2027-06-01')]))

S('william-mary-mason',short='Mason',site='https://mason.wm.edu/',route='us-direct',main='msba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.3),gmatOld=dict(avg=620),eng=dict(ielts=6.5,toefl=100,note='These are the average scores, not a cut-off.'),work=dict(avg=5),note='A GMAT or GRE is not needed. Mason advises students from abroad to apply before 1 January.',src='mason.wm.edu, Dec 2026')),
  c('msba','Business Analytics',3,'MS in Business Analytics',dict(gpa=dict(avg4=3.5),eng=dict(ielts=7,toefl=100,hard=1,note=''),work=dict(avg=2),note='A GMAT or GRE is advised, not a must. It helps with admission and scholarships.',src='mason.wm.edu, Dec 2026')),
  'Online MBA','Executive MBA'],
 career=dict(s='83% got offers',big='83%',t='of business analytics graduates got a full-time job offer. The school does not say for which year.',by=[],src='mason.wm.edu, Dec 2026'),
 aid=dict(s='Tick the box',t='Mason gives scholarships based on merit. You must say on your application that you need help.'),
 dates=dict(intake='Fall 2027',url='https://mason.wm.edu/graduate/msba/residential/admissions/',rounds=['2026-09-01','2026-12-01','2027-02-01','2027-04-15']))
