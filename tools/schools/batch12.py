# Batch 12: QS order 221-240. Facts read on the schools' own pages 24 Dec 2026.
# fit: r=[lo,hi] middle 80% | avg (m='median' when it is one) | min = advised or required. No fees, salaries or award amounts.
# dates: rounds with a full date, or roll=(short line, sentence) when the school gives no fixed or no dated deadline.
READ='2026-12-24'
C=[]
def S(slug,**k):C.append((slug,k))
def c(id,n,q=None,full=None,fit=None):return dict(id=id,n=n,q=q,full=full,fit=fit)
def offers(y,p,by,src,when='within 3 months'):return dict(s=f'{round(float(p))}% got offers',big=f'{p}%',t=f'of job seekers in the Class of {y} had an offer {when}',by=by,src=src)
def jobs(p,t,by,src):return dict(s=f'{round(float(p))}% got jobs',big=f'{p}%',t=t,by=by,src=src)


S('american-university-of-sharjah',short='AUS Sharjah',site='https://www.aus.edu/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'Master of Business Administration',dict(eng=dict(ielts=6.5,toefl=80,hard=1,note=''),note="You need a GMAT or the university's own MBA test, with no lowest score. It asks for at least 3.0 out of 4. With 2.5 to 2.99 you may get in on conditions.",src='aus.edu, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://www.aus.edu/admissions/masters-degrees/deadlines-and-important-dates-for-masters-admissions',rounds=[('For a paid assistant job','2027-05-27'),('Everyone else','2027-07-22')]))

S('baylor-university',short='Baylor',site='https://hankamer.baylor.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.52),eng=dict(ielts=7,toeflNew=4,hard=1,note=''),workNote='For students from abroad, Baylor likes 3 years of work after the degree.',note='A GMAT or GRE is optional. The average scores were 655 on the GMAT and 308 on the GRE, for the class that joined in 2024.',src='baylor.edu, Dec 2026')),
  'Online MBA'],
 career=jobs(92,'of a recent MBA class had a job within 3 months',[],'baylor.edu, Oct 2025'),
 aid=dict(s='At the interview',t='The interview is for both your place and a scholarship. You can still get one without a GMAT or GRE.'),
 dates=dict(intake='Summer 2027',url='https://hankamer.baylor.edu/mba/full-time/admissions',rounds=[('Early decision','2026-11-15'),('Round 1','2027-02-15'),('Round 2, last for international','2027-03-15'),('US only','2027-05-15')]))

S('college-of-business-abu-dhabi-university',short='Abu Dhabi Univ.',site='https://www.adu.ac.ae/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'Master of Business Administration',dict(eng=dict(ielts=6,toefl=79,hard=1,note=''),work=dict(min=3),note='It asks for at least 3.0 out of 4. With at least 2.5 you may get in on conditions.',src='adu.ac.ae, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://www.adu.ac.ae/study/colleges/college-of-business/ProgramDetail/master-of-business-administration',roll=('4 starts a year','The MBA starts in fall, winter, spring and summer. The page shows no closing dates, so ask us for the next one.')))

S('the-university-of-western-australia-business-school',short='UWA',site='https://www.uwa.edu.au/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'Master of Business Administration',dict(eng=dict(ielts=7,toefl=100,hard=1,note='UWA also needs at least 6.5 in each IELTS part.'),workNote='You need 3 years of work, or a good test score instead.',note="You need the same as 60% at UWA. Without 3 years of work, UWA accepts a GMAT of 525, a GRE of 295, a CAT of 70 or an NMAT of 170. UWA also teaches its MBA in Mumbai and Chennai.",src='uwa.edu.au, Dec 2026'))],
 dates=dict(intake='2027',url='https://www.uwa.edu.au/study/courses/master-of-business-administration-flexible-mba',rounds=[('For Trimester 1','2027-01-11'),('For Trimester 2','2027-04-19'),('For Trimester 3','2027-08-02')]))

CH=dict(ielts=7,toefl=94,toeflNew=5,hard=1,note='')
S('chapman-argyros',short='Argyros',site='https://www.chapman.edu/business/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=CH,workNote='Work is not needed, but Argyros likes 2 years or more.',note='A good GMAT or GRE helps with scholarships. There is no lowest score.',src='chapman.edu, Dec 2026')),
  c('msba','Business Analytics',3,'closed for F-1 visas',dict(eng=CH,note='Argyros is not taking students who need an F-1 student visa for this course or for its MS in Finance. Look at the MBA instead.',src='chapman.edu, Dec 2026')),
  'MS in Accounting','MS in Real Estate','MS in Behavioral and Computational Economics'],
 career=jobs(91.7,'of the MBA Class of 2023 had a job within 90 days',[],'chapman.edu, Dec 2026'),
 aid=dict(s='Apply early',t='Merit scholarships depend on when you apply. Students from abroad are looked at too.'),
 dates=dict(intake='Fall 2027',url='https://www.chapman.edu/admission/graduate/apply/deadlines.aspx',rounds=[('Early action','2026-11-01'),('Priority','2027-02-01'),('Final','2027-06-01')]))

SF=dict(ielts=6.5,toefl=90,toeflNew=4.5,hard=1,note='Beedie also needs at least 6.0 in each IELTS part.')
S('simon-fraser-beedie',short='Beedie',site='https://www.sfu.ca/beedie/',route='gen-pg',main='finance',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gmat=dict(min=515),gmatOld=dict(min=550),eng=SF,workNote='Work helps, but it is not needed.',note='These are the scores Beedie advises. A GRE of 155 in each part also works. It asks for at least a B average.',src='sfu.ca, Dec 2026')),
  c('finance','Finance',2,'MSc in Finance',dict(gmat=dict(min=555),gmatOld=dict(min=600),eng=SF,note='These are the scores Beedie advises. A GRE of 155 in each part also works. Some waivers are given for good maths marks or CFA Level 1. It asks for at least a B average.',src='sfu.ca, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://www.sfu.ca/beedie/programs/graduate/master-of-science-in-finance/admissions.html',rounds=[('Early round','2026-10-05'),('Round 1','2026-11-16'),('Round 2','2027-01-25'),('Round 3','2027-03-22'),('Round 4','2027-05-03'),('Final','2027-06-07')]))

SK=dict(ielts=6.5,toefl=80,hard=1,note='Suffolk also needs at least 6.0 in each IELTS part, or 17 in each TOEFL part.')
KS='suffolk.edu, Dec 2026'
S('suffolk-sawyer',short='Sawyer',site='https://www.suffolk.edu/business/',route='us-direct',main='msba',
 courses=[c('mba','MBA',0,'MBA',dict(eng=SK,note='A GMAT or GRE is not needed, but a good score can help.',src=KS)),
  c('management','Management',1),
  c('finance','Finance',2,'MS in Finance',dict(eng=SK,note='A GMAT or GRE is not needed. You need a statistics course from the last 5 years, or work like it.',src=KS)),
  c('msba','Business Analytics',3,'MS in Business Analytics',dict(eng=SK,note='A GMAT or GRE is not needed if you have a B in a recent statistics course, work like it, or a degree in a subject such as engineering, maths or business.',src=KS)),
  'MS in Marketing'],
 career=jobs(96,'of business analytics graduates got a job within 6 months',[],KS),
 aid=dict(s='By 1 July',t='Apply by 1 July for the fall start if you want to be looked at for a paid fellowship job.'),
 dates=dict(intake='Fall 2027',url='https://www.suffolk.edu/graduate-admission',rounds=[('Advised for international','2027-06-15'),('US only','2027-08-15')]))

TA=dict(ielts=6.5,toefl=90,toeflNew=4.5,hard=1,note='')
S('tampa-sykes',short='Sykes',site='https://www.ut.edu/',route='us-direct',main='finance',
 courses=[c('mba','MBA',0,'MBA',dict(eng=TA,workNote='Work is advised, but not needed.',note='You need a GMAT or GRE, and some waivers are given. It asks for at least 3.0 out of 4.',src='ut.edu, Dec 2026')),
  c('finance','Finance',2,'MS in Finance',dict(eng=TA,note='You need a GMAT or GRE, and some waivers are given. It asks for at least 3.0 out of 4.',src='ut.edu, Dec 2026'))],
 dates=dict(intake='August 2027',url='https://www.ut.edu/graduate-degrees/graduate-international-admissions',roll=('By the end of May','There is no fixed closing date. For the August start, Tampa asks students from abroad to finish by the end of May. For January, finish by October.')))

S('utah-eccles',short='Eccles',site='https://eccles.utah.edu/',route='us-direct',main='finance',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=dict(ielts=7,toefl=100,hard=1,note=''),work=dict(min=1),workNote='2 years or more is better.',note='You need a GMAT or GRE taken at a test centre. It asks for at least 3.0 out of 4.',src='eccles.utah.edu, Dec 2026')),
  c('finance','Finance',2,'MS in Finance',dict(gpa=dict(avg4=3.54),eng=dict(ielts=7,toefl=90,toeflNew=5,hard=1,note=''),note='This average is for the class that joined in fall 2024. It asks for at least 3.0 out of 4.',src='eccles.utah.edu, Dec 2026')),
  c('msba','Business Analytics',3,'MS in Business Analytics',dict(engNote='You need a TOEFL or IELTS. Ask us for the exact score.',note='It asks for at least 3.0 out of 4.',src='catalog.utah.edu, Dec 2026')),
  'MS in Financial Technology','MS in Information Systems'],
 dates=dict(intake='Fall 2027',url='https://eccles.utah.edu/programs/master-of-science-in-finance/admissions/',roll=('Ask us for the date','The page we could read still shows 2026. Last time, students from abroad had to apply by 1 April for finance and 23 January for the MBA. Ask us for the 2027 dates.')))

BY=dict(ielts=7,toefl=100,hard=1,note='')
S('bentley-mccallum',short='Bentley',site='https://www.bentley.edu/',route='us-direct',main='msba',
 courses=[c('mba','MBA',0,'MBA',dict(eng=BY,note='A test score is optional. If you send one, Bentley advises a GMAT of 550 or more.',src='bentley.edu, Dec 2026')),
  c('msba','Business Analytics',3,'MS in Business Analytics',dict(eng=BY,note='A test score is optional. If you send one, Bentley advises a GMAT of 600 or more. It checks 3-year degrees one by one.',src='bentley.edu, Dec 2026'))],
 aid=dict(s='Paid jobs too',t='About 30 top MBA and MS students each year get a paid assistant job, usually for 15 hours a week.'),
 dates=dict(intake='August 2027',url='https://www.bentley.edu/graduate/apply/deadlines',rounds=['2026-11-01','2026-12-14','2027-02-01',('Advised if you live abroad','2027-06-01')]))

BO=dict(gpa={'100':55,'h100':': at least 55% to 60%. It depends on your university.','src':"Bournemouth's guide for India"},eng=dict(ielts=6,hard=1,note='Bournemouth also needs at least 5.5 in each IELTS part.'),note='Bournemouth asks for a 2:2 honours degree in any subject.',src='bournemouth.ac.uk, Dec 2026')
S('bournemouth-university-business-school',short='Bournemouth',site='https://www.bournemouth.ac.uk/',route='uk-direct',main='marketing',
 courses=[c('mba','MBA',0),c('management','Management',1,'MSc International Management',BO),c('finance','Finance',2),c('msba','Business Analytics',3),
  c('marketing','Marketing',4,'MSc Marketing Management',BO),'MSc Marketing Management (Digital)','MSc Marketing and User Experience','MSc International Finance and Economics'],
 aid=dict(s='A few to try',t='For September 2027 there are the BU Global, GREAT and Commonwealth Shared scholarships. January starts have others for good marks.'),
 dates=dict(intake='September 2027',url='https://www.bournemouth.ac.uk/study/courses/msc-marketing-management',roll=('Ask us for the date','The course page shows no closing date. It starts in January and September, and applying early is advised.')))

HO=dict(eng=dict(ielts=6.5,toefl=80,hard=1,note='Some courses may ask for more.'),note='You do not need a GMAT or GRE if you have 3.2 out of 4 or more.',src='hofstra.edu, Dec 2026')
S('hofstra-zarb',short='Zarb',site='https://www.hofstra.edu/business/',route='us-direct',main='marketing',
 courses=[c('mba','MBA',0),c('finance','Finance',2,'MS in Finance',HO),c('msba','Business Analytics',3,'MS in Business Analytics',HO),c('marketing','Marketing',4,'MS in Marketing',HO)],
 dates=dict(intake='Fall 2027',url='https://www.hofstra.edu/graduate/programs/business/ms-programs/',roll=('Open all year','Zarb takes MS applications at any time. For a fall start, visa papers usually begin around 1 March, so apply early.')))

S('kent-state-university-ambassador-crawford',short='Kent State',site='https://www.kent.edu/business',route='us-direct',main='msba',
 courses=[c('mba','MBA',0),c('msba','Business Analytics',3,'MS in Business Analytics',dict(eng=dict(ielts=6.5,toefl=79,hard=1,note=''),note='A GMAT or GRE is not needed. It asks for at least 3.0 out of 4.',src='kent.edu, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://www.kent.edu/business/msba',rounds=[('For international','2027-03-15'),('US only','2027-06-15')]))

QI="Queen's guide for India"
QA={'10':6,'100':58,'h10':': at least 6.0 to 6.5.','h100':': at least 58% to 60%.','src':QI}
QB={'10':5.5,'100':53,'h10':': at least 5.5 to 6.0.','h100':': at least 53% to 55%.','src':QI}
QE=dict(ielts=6.5,hard=1,note="Queen's also needs at least 5.5 in each IELTS part.")
S('queen-s-business-school-belfast',short="Queen's Belfast",site='https://www.qub.ac.uk/',route='uk-rg',main='marketing',
 courses=[c('mba','MBA',0),
  c('management','Management',1,'MSc Management',dict(gpa=QB,eng=QE,note="Queen's asks for a 2:2 honours degree. The course is for people who did not study business.",src='qub.ac.uk, Dec 2026')),
  c('finance','Finance',2),c('msba','Business Analytics',3),
  c('marketing','Marketing',4,'MSc Marketing',dict(gpa=QA,eng=QE,note="Queen's asks for a 2:1 honours degree in any subject. The page we could read is an older one, so ask us to confirm.",src='qub.ac.uk, Dec 2026')),
  'MSc Digital Marketing and Analytics','MSc International Business'],
 aid=dict(s='Automatic',t="Queen's Business School has a scholarship for students from abroad that you get without a form. The MBA is not part of it."),
 dates=dict(intake='September 2027',url='https://www.qub.ac.uk/courses/postgraduate-taught/marketing-msc/',roll=('Ask us for the date',"Queen's has not shown a 2027 date we could read. For 2026 it advised mid-August for its business courses, but they can close early.")))

ST=dict(eng=dict(ielts=6,toeflNew=4,hard=1,note=''),note='A GMAT or GRE is optional.',src='stevens.edu, Dec 2026')
S('stevens-institute-of-technology',short='Stevens',site='https://www.stevens.edu/',route='us-direct',main='msba',
 courses=[c('mba','MBA',0),c('management','Management',1,'MS in Management',ST),
  c('msba','Business Analytics',3,'MS in Business Analytics & Artificial Intelligence',dict(ST,note='A GMAT or GRE is optional. Most who get in have studied some calculus and programming.')),
  "Master's in Financial Engineering","Master's in Accounting and Analytics","Master's in Enterprise Project Management"],
 dates=dict(intake='Fall 2027',url='https://www.stevens.edu/school-business-masters-programs-business-intelligence-analytics-admission-requirements',rounds=[('Full-time','2027-04-15')]))

LO=dict(ielts=6.5,toefl=79,toeflNew=4,hard=1,note='')
S('university-of-louisville',short='Louisville',site='https://business.louisville.edu/',route='us-direct',main='msba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.3),eng=LO,workNote='Up to 2 years or more is liked, but you can apply without it.',note='A GMAT or GRE is optional.',src='louisville.edu, Dec 2026')),
  c('msba','Business Analytics',3,'MS in Business Analytics',dict(gpa=dict(avg4=3.3),eng=LO,note='A GMAT or GRE is optional. If you need a visa, choose the campus course, not the online one.',src='louisville.edu, Dec 2026'))],
 dates=dict(intake='August 2027',url='https://business.louisville.edu/admission/graduate-programs-admissions',rounds=[('Priority','2027-05-01'),('Last date for international','2027-06-01'),('US only','2027-08-01')]))

VE=dict(ielts=6.5,toefl=90,toeflNew=4.5,hard=1,note='Victoria also needs at least 6.0 in each IELTS part. This is the rule for the whole university.')
S('victoria-gustavson',short='Gustavson',site='https://www.uvic.ca/gustavson/',route='gen-pg',main='management',
 courses=[c('mba','MBA',0,'MBA',dict(eng=VE,work=dict(min=5),note='Some people need a GMAT, GRE or EA. It depends on their work and degree. Apply by 30 April for September.',src='uvic.ca, Dec 2026')),
  c('management','Management',1,'Master in Management',dict(eng=VE,note='Ask us which marks you need. The page we could read does not show them.',src='uvic.ca, Dec 2026')),
  'Master of Global Business'],
 dates=dict(intake='September 2027',url='https://www.uvic.ca/graduate/programs/graduate-programs/credential-pages/business-cred/management-mm.php',rounds=[('For September 2027','2027-04-15'),('For January 2028','2027-07-15')]))

S('american-institute-of-applied-sciences-in-switzerland-aus',short='AUS Switzerland',site='https://www.aus.swiss/',route='gen-pg',main='management',
 courses=[c('management','Management',1,'MSc in Business Administration',dict(eng=dict(ielts=6,hard=1,note='The school also needs at least 5.5 in each IELTS part.'),note="You need a bachelor's degree from a recognised college. The course takes 1 or 2 years.",src='aus.swiss, Dec 2026'))],
 dates=dict(intake='2027',url='https://www.aus.swiss/admissions-masters',roll=('4 starts a year','The course starts in January, April, July and October. The school takes applications all year. An older page asks for them at least 10 weeks before the start.')))

S('burgundy-school-of-business-bsb',short='BSB',site='https://global.bsb-education.com/',route='gen-pg',main='management',
 courses=[c('management','Management',1,'Master in Management',dict(eng=dict(ielts=6,toefl=80,hard=1,note=''),note="You can apply with a 3-year degree. You can study fully in English, and there is a video interview.",src='bsb-education.com, Dec 2026')),
  'MSc International Business Management'],
 career=jobs(74,'of its graduates found a job in less than 4 months, in the 2025 survey',[],'bsb-education.com, Dec 2026'),
 dates=dict(intake='September 2027',url='https://bsb-education.com/en/programme/master-grande-ecole',roll=('Ask us for the date','The 18-month course starts in March 2027 and the 24-month one in September 2027. For 2026, the last date for students from abroad was mid-July.')))

S('em-strasbourg',short='EM Strasbourg',site='https://www.em-strasbourg.com/en',route='gen-pg',main='management',
 courses=[c('management','Management',1,'Master in Management',dict(engNote='The English track needs level B2, shown by an IELTS, TOEFL, TOEIC or Duolingo test. The page shows no exact score.',note='You can join with a 3-year degree. You take its entrance exam for students from abroad, and a GMAT can replace one part of it.',src='em-strasbourg.com, Dec 2026')),
  'Master in European Management Studies'],
 dates=dict(intake='September 2027',url='https://www.em-strasbourg.com/en/student/pge-entrance-exam-international-students',rounds=[('Best if you need a visa','2027-06-30'),('Closes','2027-08-31')]))
