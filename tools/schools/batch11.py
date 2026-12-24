# Batch 11: QS order 201-220. Facts read on the schools' own pages 24 Dec 2026.
# fit: r=[lo,hi] middle 80% | avg (m='median' when it is one) | min = advised or required. No fees, salaries or award amounts.
# dates: rounds with a full date, or roll=(short line, sentence) when the school gives no fixed or no dated deadline.
READ='2026-12-24'
C=[]
def S(slug,**k):C.append((slug,k))
def c(id,n,q=None,full=None,fit=None):return dict(id=id,n=n,q=q,full=full,fit=fit)
def offers(y,p,by,src,when='within 3 months'):return dict(s=f'{round(float(p))}% got offers',big=f'{p}%',t=f'of job seekers in the Class of {y} had an offer {when}',by=by,src=src)
def jobs(p,t,by,src):return dict(s=f'{round(float(p))}% got jobs',big=f'{p}%',t=t,by=by,src=src)


S('ehl-hospitality-business-school',short='EHL',site='https://www.ehl.edu/',route='gen-pg',main='management',
 courses=[c('management','Management',1,'Master in Hospitality Management',dict(eng=dict(ielts=7,toeflNew=5,hard=1,note='EHL also needs 7.0 in IELTS speaking and listening, or 5 in the same TOEFL parts.'),workNote='You need at least 6 months of hotel or service work. Internships count.',note="You need a bachelor's degree in hospitality, tourism or business. Business graduates also take a short hospitality course.",src='gs.ehl.edu, Dec 2026')),
  'MSc in Global Hospitality Business'],
 dates=dict(intake='September 2027',url='https://gs.ehl.edu/admission-fees/master-in-hospitality-management',rounds=[('If you need a visa','2027-05-31'),('Everyone else','2027-06-15')]))

WF=dict(ielts=7.5,toeflNew=5,note='These are the lowest scores the school advises, not a strict cut-off.')
S('wake-forest-university',short='Wake Forest',site='https://business.wfu.edu/',route='us-direct',main='msba',
 courses=[c('management','Management',1,'MS in Management',dict(eng=WF,note='You need a GMAT or GRE unless you studied in the US with good marks.',src='business.wfu.edu, Dec 2026')),
  c('msba','Business Analytics',3,'MS in Business Analytics',dict(gpa=dict(avg4=3.5),gmatOld=dict(avg=685),eng=WF,note='The average GRE total is 320. These are averages over the last three classes. You need a GMAT or GRE unless you studied in the US with good marks.',src='business.wfu.edu, Dec 2026')),
  'MBA','Online MBA'],
 career=jobs(92,'of the business analytics Class of 2025 had a job',[],'business.wfu.edu, Dec 2026'),
 aid=dict(s='Automatic',t='There is no extra form for a scholarship. Those who apply early are looked at first.'),
 dates=dict(intake='July 2027',url='https://business.wfu.edu/masters-in-business-analytics/application-process/',rounds=['2026-10-15','2027-01-15',('Round 3, last if you need a visa','2027-03-15'),('Round 4, already in the US','2027-05-15'),('Round 5, US only','2027-06-30')]))

S('fsu-college-of-business-florida-state-university',short='Florida State',site='https://wertheim.fsu.edu/',route='us-direct',main='finance',
 courses=[c('finance','Finance',2,'MS in Finance',dict(eng=dict(ielts=7,toeflNew=5,hard=1,note=''),note='A GMAT or GRE is optional. You need earlier courses in accounting, business finance, investments and corporate finance. An internship is advised.',src='wertheim.fsu.edu, Dec 2026')),
  'MS in Business Analytics','MS in Management Information Systems','MS in Risk Management and Insurance'],
 aid=dict(s='By 15 January',t='Apply by 15 January if you want to be looked at for a paid assistant job. Your marks count.'),
 dates=dict(intake='June 2027',url='https://wertheim.fsu.edu/msf',rounds=[('Priority','2027-01-15'),('Final, earlier for some','2027-03-01')]))

BR=dict(eng=dict(ielts=7,toefl=100,note='These are the lowest scores Brandeis advises.'),note='A GMAT or GRE is optional. You can apply with a 3-year degree.',src='brandeis.edu, Dec 2026')
S('brandeis-university-school-of-business-economics',short='Brandeis',site='https://www.brandeis.edu/global/',route='us-direct',main='msba',
 courses=[c('mba','MBA',0,'MBA',BR),c('finance','Finance',2,'MS in Finance',BR),c('msba','Business Analytics',3,'MS in Business Analytics',BR),
  'MA in International Economics and Finance'],
 aid=dict(s='Automatic',t='Brandeis looks at every admitted student for a scholarship. There is no extra form.'),
 dates=dict(intake='Fall 2027',url='https://www.brandeis.edu/global/academics/msba/admissions.html',roll=('Ask us for the date','The page we could read still shows older dates, with rounds in November, January, March and April. Ask us for the 2027 dates, and apply early.')))

ME=dict(ielts=6.5,toefl=90,hard=1,note='Massey also needs at least 6.0 in each IELTS part.')
S('massey-university',short='Massey',site='https://www.massey.ac.nz/',route='gen-pg',main='msba',
 courses=[c('mba','MBA',0,'Master of Business Administration',dict(eng=ME,work=dict(min=3),note='The MBA is open to students from abroad on campus in New Zealand.',src='massey.ac.nz, Dec 2026')),
  c('finance','Finance',2,'Master of Finance'),
  c('msba','Business Analytics',3,'Master of Analytics',dict(eng=ME,note="You need a related bachelor's degree with a B- average in the higher courses. Massey made this course to start in Semester 1, which is February.",src='massey.ac.nz, Dec 2026'))],
 dates=dict(intake='July 2027',url='https://www.massey.ac.nz/study/admission-and-enrolment/key-admission-and-course-enrolment-dates/admission-application-due-dates/',rounds=[('For Semester 1','2026-10-31'),('For Semester 2','2027-05-01')]))

S('south-carolina-moore',short='Moore',site='https://sc.edu/study/colleges_schools/moore/',route='us-direct',main='management',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=dict(ielts=7,toefl=95,hard=1,note=''),workNote='The strongest applicants have 2 years or more.',note='You need a GMAT or GRE, and a few waivers are given. The MBA starts in June, and 15 January is the round for students from abroad.',src='sc.edu, Dec 2026')),
  c('management','Management',1,'Master of International Business',dict(eng=dict(ielts=6.5,toefl=80,hard=1,note=''),note='You need a good GMAT or GRE. Some people can skip it, such as those with very high marks or 5 years of work.',src='sc.edu, Dec 2026')),
  "Master's in Business Analytics",'Professional MBA'],
 dates=dict(intake='August 2027',url='https://sc.edu/study/colleges_schools/moore/study/international_business/degree_programs/master_of_international_business/admission_requirements/',roll=('Ask us for the date','Moore still shows its dates for 2026: 1 December, 1 February and 15 March. Ask us for the 2027 dates, and apply early.')))

CK=dict(ielts=6.5,toefl=85,toeflNew=4.5,hard=1,note='Clark also needs at least 6.0 in each IELTS part, or 20 in each TOEFL part.')
S('clark-university-school-of-business',short='Clark',site='https://www.clarku.edu/business/',route='us-direct',main='msba',
 courses=[c('mba','MBA',0,'MBA',dict(eng=CK,note='You need a GMAT or GRE for the campus MBA, unless you have 3.2 out of 4 or more.',src='clarku.edu, Dec 2026')),
  c('management','Management',1),c('finance','Finance',2,'MS in Finance',dict(eng=CK,note='A GMAT or GRE is not needed.',src='clarku.edu, Dec 2026')),
  c('msba','Business Analytics',3,'MS in Business Analytics',dict(eng=CK,note='A GMAT or GRE is not needed. You need one maths or statistics course and one Python or SQL course, with a B or better.',src='clarku.edu, Dec 2026')),
  c('marketing','Marketing',4,'closed for now',dict(eng=CK,note='Clark is not taking new students for this course right now. It suggests Business Analytics or Finance instead.',src='clarku.edu, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://www.clarku.edu/graduate-admissions/apply/',rounds=[('Last date for international','2027-06-01')]))

GA=dict(engNote='You need an English test such as IELTS. Ask us for the exact score.',note='Galway counts 55% from India as a 2:2 and 65% as a 2:1. If your college is in the NIRF top 100, that is 52% and 62%. Ask us which one your course needs.',src="Galway's guide for India, Dec 2026")
S('j-e-cairnes-school-of-business-economics-nui-galway',short='Galway',site='https://www.universityofgalway.ie/',route='ie-pg',main='marketing',
 courses=[c('management','Management',1,'MSc International Management',GA),c('finance','Finance',2),c('msba','Business Analytics',3,'MSc Business Analytics',GA),
  c('marketing','Marketing',4,'MSc Marketing Management',GA),'MSc Digital Marketing','MSc Marketing Practice'],
 aid=dict(s='Two to try',t='Students from India can try for the Government of Ireland Scholarship, and Galway has its own merit scholarships.'),
 dates=dict(intake='September 2027',url='https://www.universityofgalway.ie/courses/taught-postgraduate-courses/marketing-management.html',roll=('Ask us for the date','Galway shows no closing date on these course pages. The next start is September 2027, so apply early for your visa.')))

S('colorado-state-university',short='Colorado State',site='https://biz.colostate.edu/',route='us-direct',main='finance',
 courses=[c('finance','Finance',2,'Master of Finance',dict(gmat=dict(min=555),eng=dict(ielts=6.5,toeflNew=4.5,hard=1,note=''),note='Colorado State advises this GMAT score, or a GRE total of 320. With more than 3.2 out of 4 you may skip the test. It asks for at least 3.0 out of 4.',src='biz.colostate.edu, Dec 2026')),
  'Impact MBA','Online MBA'],
 aid=dict(s='By 1 February',t='Apply by 1 February to be looked at for all the money help there is.'),
 dates=dict(intake='Fall 2027',url='https://biz.colostate.edu/academics/graduate-programs/master-of-finance/admissions',rounds=[('Scholarship priority','2027-02-01'),('Last date for international','2027-05-01'),('US only','2027-07-01')]))

S('the-john-molson-school-of-business',short='John Molson',site='https://www.concordia.ca/jmsb.html',route='gen-pg',main='msba',
 courses=[c('finance','Finance',2,'MSc Finance'),
  c('msba','Business Analytics',3,'MSc Business Analytics and Technology Management',dict(eng=dict(ielts=7,toefl=90,toeflNew=4.5,hard=1,note='John Molson also needs at least 6.5 in each IELTS part, or 20 in each TOEFL part.'),note="You need a bachelor's degree in any subject with a B average, also in your last two years. Its page does not ask for a GMAT.",src='concordia.ca, Dec 2026')),
  'MSc Management'],
 dates=dict(intake='Fall 2027',url='https://www.concordia.ca/academics/graduate/business-analytics-and-technology-management-msc.html',rounds=[('For the fall start','2027-02-01')]))

S('cal-poly-orfalea',short='Cal Poly',site='https://orfalea.calpoly.edu/',route='us-direct',main='msba',
 courses=[c('msba','Business Analytics',3,'MS in Business Analytics',dict(eng=dict(ielts=6.5,toefl=80,toeflNew=4.5,hard=1,note='This is the lowest score for the whole university.'),note='A GMAT or GRE is not needed this year, but it helps if you have less than 3.0 out of 4. You need at least 2.5, and most who get in have more than 3.0.',src='calpoly.edu, Dec 2026')),
  'MBA'],
 dates=dict(intake='Fall 2027',url='https://orfalea.calpoly.edu/graduate-programs/ms-business-analytics/apply',rounds=[('Priority','2027-02-01'),('Last date for international','2027-04-01'),('US only','2027-06-01')]))

HU='You may need a TOEFL, IELTS, PTE or Duolingo test. Hult decides this for each person, and shows no fixed score.'
S('hult-international-business-school',short='Hult',site='https://www.hult.edu/',route='us-direct',main='msba',
 courses=[c('msba','Business Analytics',3,"Master's in Business Analytics & AI",dict(engNote=HU,note="You need a business-related bachelor's degree, or any other degree and 1 year of related work.",src='hult.edu, Dec 2026')),
  c('marketing','Marketing',4,'closed for now',dict(engNote=HU,note='Hult is not taking new applications for this course. Ask us about its other courses.',src='hult.edu, Dec 2026')),
  "Master's in Management","Master's in Finance",'Global One-Year MBA'],
 career=jobs(82,'of students from abroad at its US campuses found work in the US',[],'hult.edu, Dec 2026'),
 aid=dict(s='By 31 December',t='The date shown for scholarships is 31 December 2026. They are based on merit and get harder to win later in the year.'),
 dates=dict(intake='September 2027',url='https://www.hult.edu/masters/admissions/',roll=('Apply early','Hult shows no closing date. It gives an answer within 2 weeks, and advises you to apply early for your visa.')))

SC=dict(ielts=6.5,toefl=90,toeflNew=4.5,hard=1,note='')
SN='The averages for all its MS courses are about 650 on the older GMAT and 309 on the GRE. There is no lowest score, and some waivers are given.'
S('santa-clara-leavey',short='Leavey',site='https://www.scu.edu/business/',route='us-direct',main='marketing',
 courses=[c('msba','Business Analytics',3,'MS in Business Analytics',dict(gpa=dict(avg4=3.48),eng=SC,work=dict(avg=2.6),note=SN,src='scu.edu, Dec 2026')),
  c('marketing','Marketing',4,'MS in Marketing',dict(eng=SC,note=SN,src='scu.edu, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://www.scu.edu/business/ms/ms-marketing/',rounds=[('Priority','2027-04-01'),('Final','2027-06-01')]))

DX=dict(ielts=6.5,toeflNew=4.5,hard=1,note='Drexel also needs 6.5 in IELTS speaking and listening.')
S('drexel-lebow',short='LeBow',site='https://www.lebow.drexel.edu/',route='us-direct',main='msba',
 courses=[c('mba','MBA',0,'MBA',dict(eng=DX,note='A GMAT or GRE is not needed, but it can help you get a scholarship.',src='lebow.drexel.edu, Dec 2026')),
  c('msba','Business Analytics',3,'MS in Applied AI and Business Analytics',dict(eng=DX,note='A GMAT or GRE is not needed, but it can help you get a scholarship.',src='lebow.drexel.edu, Dec 2026'))],
 career=jobs(93,"of all its MBA and master's graduates from 2025 had a job within a year",[],'lebow.drexel.edu, Dec 2026'),
 aid=dict(s='By 1 March',t='Apply by 1 March to get priority for a scholarship. A good GMAT or GRE can help.'),
 dates=dict(intake='Fall 2027',url='https://www.lebow.drexel.edu/admissions/graduate-admissions/application-requirements/graduate-application-deadlines',rounds=[('Scholarship priority','2027-03-01'),('Last date for international','2027-05-01')]))

OE=dict(ielts=7,toefl=96,toeflNew=5,hard=1,note='')
S('oregon-lundquist',short='Lundquist',site='https://business.uoregon.edu/',route='us-direct',main='finance',
 courses=[c('mba','MBA',0,'Oregon MBA',dict(eng=OE,work=dict(min=2),note='A GMAT or GRE is optional. It helps if you have less than 3.0 out of 4 or less than 2 years of work.',src='business.uoregon.edu, Dec 2026')),
  c('finance','Finance',2,'MS in Finance',dict(eng=OE,note='A GMAT or GRE is optional. It helps if you have less than 3.25 out of 4.',src='business.uoregon.edu, Dec 2026')),
  'MS in Management','Master of Accounting'],
 aid=dict(s='By 15 January',t='The priority date for scholarships is 15 January. Applying early also helps you get a paid campus job.'),
 dates=dict(intake='Fall 2027',url='https://business.uoregon.edu/programs/ms-finance/apply',rounds=[('Early decision','2026-11-15'),('Scholarship priority','2027-01-15'),('For international','2027-03-15'),('Last scholarship date','2027-05-15'),('Final','2027-07-23')]))

RV=dict(eng=dict(ielts=7,toefl=80,toeflNew=4,hard=1,note='The university also needs at least 6.0 in each IELTS part.'),note='A GMAT or GRE is optional, but it can help you get a scholarship. The university asks for at least 3.0 out of 4.',src='ucr.edu, Dec 2026')
S('gary-anderson-graduate-school-of-management',short='UC Riverside',site='https://business.ucr.edu/',route='us-direct',main='finance',
 courses=[c('mba','MBA',0,'MBA',RV),c('finance','Finance',2,'Master of Finance',RV),c('msba','Business Analytics',3,'MS in Business Analytics',RV),
  'Master of Professional Accountancy','Professional MBA','Online MBA'],
 dates=dict(intake='Fall 2027',url='https://business.ucr.edu/graduate/admissions',rounds=[('Priority','2026-12-15'),('Round 2','2027-01-31'),('Round 3','2027-03-31'),('Final','2027-08-01')]))

FE=dict(ielts=6.5,toefl=80,hard=1,note='')
FS='fairfield.edu, Dec 2026'
S('fairfield-dolan',short='Dolan',site='https://www.fairfield.edu/',route='us-direct',main='marketing',
 courses=[c('mba','MBA',0,'MBA',dict(gmatOld=dict(min=500),eng=FE,note='Dolan likes at least 3.0 out of 4. Some GMAT waivers are given.',src=FS)),
  c('management','Management',1,'MS in Management',dict(eng=FE,note='A GMAT is not needed. Dolan likes at least 3.0 out of 4.',src=FS)),
  c('finance','Finance',2,'MS in Finance',dict(gmatOld=dict(min=500),eng=FE,note='Dolan likes at least 3.0 out of 4. Some GMAT waivers are given.',src=FS)),
  c('msba','Business Analytics',3,'MS in Business Analytics',dict(gmatOld=dict(min=500),eng=FE,note='Dolan likes at least 3.0 out of 4. Some GMAT waivers are given.',src=FS)),
  c('marketing','Marketing',4,'MS in Marketing Analytics and Strategy',dict(eng=FE,note='A GMAT is not needed. Dolan likes at least 3.0 out of 4.',src=FS)),
  'MS in Accounting','MS in Financial Technology'],
 dates=dict(intake='Fall 2027',url='https://www.fairfield.edu/admission-and-aid/apply/graduate-admission/dolan-programs-admission/index.html',roll=('3 months before','Dolan takes applications all year. Students from abroad must send all papers at least 3 months before the start.')))

S('em-normandie',short='EM Normandie',site='https://en.em-normandie.com/',route='gen-pg',main='management',
 courses=[c('management','Management',1,'Master in Management',dict(engNote='An older page of the school asks for 6.0 in IELTS or 83 in TOEFL. Ask us to confirm the score for 2027.',note='You can join after a 3-year degree. Many courses are taught in English, in France, Dublin, Dubai or Oxford.',src='em-normandie.com, Dec 2026')),
  'MSc Supply Chain Management','MSc International Marketing and Business Development','MSc International Events Management'],
 career=jobs(87,'of 2025 graduates had a job in the 2026 survey',[],'em-normandie.com, Dec 2026'),
 dates=dict(intake='September 2027',url='https://join.em-normandie.com/Inscription',roll=('Open now','Applications for September 2027 opened on 18 November 2026. The school shows no closing date, and takes students while places are left.')))

QE=dict(ielts=6.5,hard=1,note='Queen Mary also needs at least 6.0 in each IELTS part.')
QS='qmul.ac.uk, Dec 2026'
QI=' For India it looks at your marks and your college, and shows no fixed percentage.'
S('school-of-business-and-management-queen-mary-university-of-london',short='Queen Mary',site='https://www.qmul.ac.uk/',route='uk-rg',main='marketing',
 courses=[c('management','Management',1,'Management MSc',dict(eng=QE,note='Queen Mary asks for a 2:2 honours degree in any subject.'+QI,src=QS)),
  c('finance','Finance',2,'Accounting and Finance MSc',dict(eng=QE,note='Queen Mary asks for a 2:2 honours degree with enough maths in it.'+QI,src=QS)),
  c('msba','Business Analytics',3,'Business Analytics MSc',dict(eng=QE,note='Queen Mary asks for a 2:1 honours degree with good maths and statistics.'+QI,src=QS)),
  c('marketing','Marketing',4,'Marketing MSc',dict(eng=QE,note='Queen Mary asks for a 2:2 honours degree in any subject.'+QI,src=QS)),
  'Marketing and Digital Analytics MSc','International Financial Management MSc'],
 aid=dict(s='For abroad',t='Queen Mary has scholarships for strong students from abroad who start in September 2027. You need an offer first.'),
 dates=dict(intake='September 2027',url='https://www.qmul.ac.uk/postgraduate/taught/coursefinder/courses/marketing-msc/',roll=('Ask us for the date','Queen Mary shows no closing date on its course pages. Marketing and Management start in January and September.')))

S('rmit-graduate-school-of-business-and-law',short='RMIT',site='https://www.rmit.edu.au/',route='gen-pg',main='finance',
 courses=[c('finance','Finance',2,'Master of Finance',dict(eng=dict(ielts=6.5,hard=1,note='RMIT also needs at least 6.0 in each IELTS part. It does not take tests done at home.'),note='Ask us which marks you need from India. RMIT does not show them on this course page.',src='rmit.edu.au, Dec 2026')),
  'Master of International Business'],
 dates=dict(intake='July 2027',url='https://www.rmit.edu.au/study-with-us/levels-of-study/postgraduate-study/masters-by-coursework/master-of-finance-mc201/apply-now',roll=('Not announced yet','RMIT has not set the closing date for the 19 July 2027 start. If you need a visa, it advises you to apply 4 to 8 weeks before classes. The 1 March start closes on 3 March.')))
