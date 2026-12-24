# Batch 14: QS order 261-280. Facts read on the schools' own pages 24 Dec 2026.
# fit: r=[lo,hi] middle 80% | avg (m='median' when it is one) | min = advised or required. No fees, salaries or award amounts.
# dates: rounds with a full date, or roll=(short line, sentence) when the school gives no fixed or no dated deadline.
READ='2026-12-24'
C=[]
def S(slug,**k):C.append((slug,k))
def c(id,n,q=None,full=None,fit=None):return dict(id=id,n=n,q=q,full=full,fit=fit)
def offers(y,p,by,src,when='within 3 months'):return dict(s=f'{round(float(p))}% got offers',big=f'{p}%',t=f'of job seekers in the Class of {y} had an offer {when}',by=by,src=src)
def jobs(p,t,by,src):return dict(s=f'{round(float(p))}% got jobs',big=f'{p}%',t=t,by=by,src=src)


S('houston-bauer',short='Bauer',site='https://www.bauer.uh.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Professional MBA',dict(eng=dict(ielts=6.5,toefl=100,hard=1,note=''),workNote='Bauer looks for at least 2 years of work.',note='Bauer now lists only its Professional, Online and Executive MBAs, and no full-time one. Ask us before you plan a student visa. It does not count a 3-year degree as equal to a 4-year one.',src='bauer.uh.edu, Dec 2026')),
  'Online MBA','Executive MBA'],
 dates=dict(intake='Fall 2027',url='https://www.bauer.uh.edu/mba/professional/apply/',rounds=[('For international','2027-05-01'),('US only','2027-07-01')]))

S('mib-trieste-school-of-management',short='MIB Trieste',site='https://mib.edu/en/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'MBA in International Business',dict(engNote='You need good English. The school shows no test or score.',work=dict(avg=7.5),workNote='You need at least 3 years. Internships and a PhD can count.',note="You need a bachelor's degree in any subject. The averages are from its last three classes, where the average age was 32.",src='mib.edu, Dec 2026')),
  c('finance','Finance',2),'Master in Insurance and Risk Management','Executive MBA in Business Innovation'],
 career=jobs(95,'is the job placement rate the school shows for this MBA',[],'mib.edu, Dec 2026'),
 dates=dict(intake='September 2027',url='https://mib.edu/en/programs/mba-master-programs/mba-in-international-business/admissions/how-to-apply',rounds=[('From outside the EU','2027-08-05'),('From the EU','2027-09-15')]))

S('missouri-trulaske',short='Trulaske',site='https://business.missouri.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'online only',dict(engNote='You need a TOEFL or IELTS. Ask us for the exact score.',workNote='Work helps, but it is not needed.',note='The Crosby MBA is now fully online, so the university gives no student visa papers for it. Its campus MBA in Analytics takes only students from abroad on a J-1 visa right now. A GMAT or GRE is not needed.',src='missouri.edu, Dec 2026')),
  'MBA in Analytics'],
 dates=dict(intake='Fall 2027',url='https://business.missouri.edu/graduate-admissions/crosby-mba-admissions',rounds=[('Scholarship priority','2027-01-01'),('Final, online MBA','2027-08-14')]))

S('otago-business-school',short='Otago',site='https://www.otago.ac.nz/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'Master of Business Administration',dict(eng=dict(ielts=6.5,toefl=90,toeflNew=4.5,hard=1,note='Otago also needs at least 6.0 in each IELTS part.'),work=dict(min=3),note="You need a GMAT or Otago's own MBA test. The campus MBA takes 15 months in Dunedin. There is an online one too.",src='otago.ac.nz, Dec 2026'))],
 dates=dict(intake='March 2027',url='https://www.otago.ac.nz/mba',roll=('Until seats are full','The campus MBA starts each March. Otago takes students until the class is full. If you still need a visa, ask us if March 2028 is safer for you.')))

S('pepperdine-graziadio',short='Graziadio',site='https://bschool.pepperdine.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(engNote='You may need a TOEFL, IELTS, PTE or Duolingo test from the last 2 years. The page shows no lowest score for this MBA.',work=dict(avg=3),note='A GMAT or GRE is optional. The work average is for the class that joined in fall 2026.',src='bschool.pepperdine.edu, Dec 2026')),
  'Online MBA','Executive MBA'],
 dates=dict(intake='August 2027',url='https://bschool.pepperdine.edu/admission/deadlines/',rounds=[('Last date for international','2027-05-27'),('US only','2027-07-29')]))

S('school-of-management-university-at-buffalo',short='Buffalo',site='https://management.buffalo.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=dict(ielts=6.5,toefl=79,toeflNew=4,hard=1,note='This is the lowest score for the whole university.'),note='The university takes all 3-year degrees from accredited colleges in India. The page we could read says a GMAT or GRE is optional.',src='buffalo.edu, Dec 2026')),
  'MS in Management','Online MBA'],
 career=jobs(85,'had a job within 3 months, in its 2026 figures',[],'management.buffalo.edu, Dec 2026'),
 aid=dict(s='By 15 January',t='Send everything by 15 January to be looked at for a scholarship or a paid assistant job. Students from abroad can get them too.'),
 dates=dict(intake='Fall 2027',url='https://management.buffalo.edu/degree-programs/master-of-business-mba/admissions/process-deadlines.html',rounds=[('Early','2026-10-15'),('Scholarship priority','2027-01-15'),('Last date for international','2027-03-15'),('Already in the US','2027-04-15'),('Last, in the US','2027-06-01')]))

S('telfer-school-of-management',short='Telfer',site='https://telfer.uottawa.ca/en/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'MBA',dict(gmat=dict(min=525),gmatOld=dict(min=550),eng=dict(ielts=7,toefl=100,hard=1,note='In IELTS you need 7 in three parts and at least 6 in the other one.'),work=dict(min=3),note='A GRE total of 310 also works. Telfer asks for about 70% on its own scale.',src='telfer.uottawa.ca, Dec 2026')),
  'MSc in Management','Executive MBA'],
 dates=dict(intake='September 2027',url='https://telfer.uottawa.ca/en/mba/admission/',rounds=[('Last date for international','2027-03-01'),('Canadians only','2027-05-15')]))

S('temple-university-fox-school-of-business',short='Fox',site='https://www.fox.temple.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'MBA',dict(eng=dict(ielts=6.5,toefl=79,toeflNew=4.5,hard=1,note=''),work=dict(min=2),note='A GMAT or GRE is optional, but with less than 3.0 out of 4 you may be asked for one.',src='temple.edu, Dec 2026')),
  'Management (MiM)','Executive MBA'],
 aid=dict(s='By 1 March',t='1 March is the last date to be looked at for a scholarship for the fall start.'),
 dates=dict(intake='Fall 2027',url='https://www.fox.temple.edu/admissions/graduate-admissions/admissions-calendar',rounds=[('Early','2026-12-15'),('Last date for international','2027-03-01'),('US only','2027-06-30')]))

S('texas-christian-neely',short='Neeley',site='https://www.neeley.tcu.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=dict(ielts=7,toefl=100,hard=1,note=''),workNote='About 3 to 5 years is ideal.',note='A GMAT, GRE or EA is optional.',src='neeley.tcu.edu, Dec 2026')),
  'Professional MBA','Executive MBA'],
 career=jobs(89,'of the Class of 2025 had a full-time job within 3 months',[],'neeley.tcu.edu, Dec 2026'),
 aid=dict(s='Common here',t='More than half of the full-time MBA students get a scholarship.'),
 dates=dict(intake='August 2027',url='https://www.neeley.tcu.edu/Graduate-Programs/MBA/Requirements',rounds=['2026-11-01',('Round 2, last if you need a visa','2027-03-01'),'2027-05-01',('Round 4, if seats are left','2027-06-01')]))

S('willamette-atkinson',short='Atkinson',site='https://willamette.edu/academics/mba/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=dict(ielts=6.5,toefl=88,hard=1,note=''),note='For students from abroad, the school talks about taking a GMAT or GRE by April. Ask us if you can skip it.',src='willamette.edu, Dec 2026')),
  'One-Year MBA','MS in Accounting and Finance'],
 aid=dict(s='Very common',t='The school says almost every full-time MBA student gets a scholarship.'),
 dates=dict(intake='August 2027',url='https://willamette.edu/admissions/international/mba',rounds=[('For international','2027-05-15')]))

DR=dict(ielts=7,toefl=95,toeflNew=5,hard=1,note='Drucker also needs at least 6.5 in each IELTS part. With 6.0 overall you can try its pathway course.')
S('claremont-drucker',short='Drucker',site='https://www.cgu.edu/school/drucker-school-of-management/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Drucker Early Career MBA',dict(eng=DR,workNote='3 years is advised, but not needed.',note='You need a GMAT or GRE, but waivers are given.',src='cgu.edu, Dec 2026')),
  c('finance','Finance',2,'MS in Finance',dict(eng=DR,note='You need a GMAT or GRE. You may skip it with a business, science or engineering degree, or 5 years of work with numbers. You also need a B in financial accounting.',src='cgu.edu, Dec 2026'))],
 aid=dict(s='Automatic',t='Every applicant is looked at for a fellowship. There is no extra form.'),
 dates=dict(intake='Fall 2027',url='https://www.cgu.edu/news/2026/08/drucker-school-application-deadlines-for-2027-how-to-apply/',rounds=[('Priority','2027-02-01'),('Finance, international','2027-06-01'),('MBA, international','2027-07-05'),('US only','2027-08-01')]))

RN='You need an English test. Ask us for the exact score for this course.'
S('rowan-university',short='Rohrer',site='https://business.rowan.edu/',route='us-direct',main='finance',
 courses=[c('mba','MBA',0,'Master of Business Administration',dict(engNote=RN,note='A GMAT or GRE is optional. Rowan asks for at least 2.5 out of 4.',src='rowan.edu, Dec 2026')),
  c('finance','Finance',2,'MS in Finance',dict(engNote=RN,note='A GMAT or GRE is optional. Rowan asks for at least 3.0 out of 4. The course runs online and on campus. For a visa you need the campus one.',src='rowan.edu, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://www.rowan.edu/academics/degrees-programs/ms-in-finance/',rounds=[('For the fall start','2027-07-01')]))

ZE=dict(ielts=7,toefl=100,toeflNew=5,note='These are the lowest scores Zicklin advises.')
S('baruch-college-zicklin',short='Zicklin',site='https://zicklin.baruch.cuny.edu/',route='us-direct',main='finance',
 courses=[c('mba','MBA',0,'MBA',dict(gpa=dict(avg4=3.4),eng=ZE,work=dict(avg=7),workNote='You need at least 2 years.',note='The average GMAT is 622.',src='zicklin.baruch.cuny.edu, Dec 2026')),
  c('finance','Finance',2,'MS in Finance',dict(gpa=dict(avg4=3.4),eng=ZE,work=dict(avg=3),workNote='Work is not needed.',note='The average GMAT is 610. These averages are for all its MS courses together.',src='zicklin.baruch.cuny.edu, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://zicklin.baruch.cuny.edu/academic-programs/graduate/grad-admissions/application-process/application-deadlines/',rounds=['2027-03-01','2027-04-01','2027-05-01','2027-06-01']))

GT=dict(ielts=6.5,toefl=79,toeflNew=4,hard=1,note='')
S('kentucky-gatton',short='Gatton',site='https://gatton.uky.edu/',route='us-direct',main='finance',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=dict(ielts=6.5,toefl=79,hard=1,note=''),note='Gatton asks for a 4-year degree with at least 2.75 out of 4. A GMAT or GRE is advised. You may skip it with 1 year of work and 3.0 out of 4. This MBA starts in summer.',src='gatton.uky.edu, Dec 2026')),
  c('finance','Finance',2,'MS in Finance',dict(eng=GT,note='Gatton asks for at least 2.75 out of 4. The page does not ask for a GMAT, but a good score can help with a scholarship.',src='gatton.uky.edu, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://gatton.uky.edu/prc/msf',rounds=[('MBA, international','2027-01-15'),('Finance, international','2027-04-15'),('Finance, US only','2027-07-23')]))

S('sobey-school-of-business-saint-mary-s-university',short='Sobey',site='https://www.smu.ca/academics/sobey/',route='gen-pg',main='finance',
 courses=[c('mba','MBA',0,'MBA',dict(eng=dict(ielts=7,hard=1,note='Sobey also needs at least 6.5 in each IELTS part.'),workNote='2 years is liked. With a 3-year degree you need 3 years.',note='Sobey asks for at least a B average, or 3.0. It looks at 3-year degrees one by one.',src="Sobey's 2026 brochure, read Dec 2026")),
  c('finance','Finance',2,'Master of Finance',dict(eng=dict(ielts=6.5,hard=1,note='Sobey also needs at least 6.0 in each IELTS part. With 6.0 overall you can take its English course first.'),note='You also need an official English test from the last 2 years.',src="Sobey's 2026 brochure, read Dec 2026"))],
 dates=dict(intake='September 2027',url='https://www.smu.ca/academics/sobey/mba-apply.html',roll=('Ask us for the date','For 2026, students from abroad had to apply by 1 April for finance and by the middle or end of May for the MBA. Ask us for the 2027 dates.')))

MD=dict(eng=dict(ielts=6.5,toefl=80,toeflNew=4,hard=1,note=''),note='You need a GMAT, GRE or LSAT, but some waivers are given. The school suggests at least 3.0 out of 4.',src='umassd.edu, Dec 2026')
S('university-of-massachusetts-dartmouth',short='Charlton',site='https://www.umassd.edu/charlton/',route='us-direct',main='finance',
 courses=[c('mba','MBA',0,'MBA',MD),c('finance','Finance',2,'MS in Finance',MD)],
 dates=dict(intake='Fall 2027',url='https://www.umassd.edu/charlton/programs/graduate/faq/',rounds=[('For international','2027-06-01')]))

S('bhms-business-hotel-management-school',short='BHMS',site='https://www.bhms.ch/',route='gen-pg',main='management',
 courses=[c('management','Management',1,'MSc in Global Business Management',dict(eng=dict(ielts=6,hard=1,note=''),note="You need a bachelor's degree in any subject. The degree is given with Robert Gordon University in the UK, and takes 1 year. If you are 30 or older, ask us about the visa rules.",src='bhms.ch, Dec 2026')),
  'MSc in International Hospitality Business Management','MSc in International Tourism Management','MBA with specialisations'],
 aid=dict(s='A few, partial',t='BHMS has a small number of partial scholarships, based on your profile and merit.'),
 dates=dict(intake='August 2027',url='https://www.bhms.ch/admissions/requirements-intakes',roll=('3 starts in 2027','Classes start on 22 February, 16 August and 15 November 2027. BHMS shows no closing date, but says a visa can take up to 12 weeks.')))

S('esdes-business-school',short='ESDES',site='https://www.esdes.fr/en/',route='gen-pg',main='management',
 courses=[c('management','Management',1,'Master in Management',dict(engNote='You need a TOEIC, TOEFL, IELTS or Cambridge test, unless you studied in English for 2 years. ESDES shows no lowest score, but the test counts for 4 of 20 points.',note="You need a 3-year degree. The course is fully in English, and there is an online interview.",src='esdes.fr, Dec 2026')),
  'Master in International Business Administration','Master in International Supply Chain and Purchasing','MSc in Impact Finance and Fintech Management'],
 dates=dict(intake='September 2027',url='https://www.esdes.fr/en/welcome/programs/master-in-management/',roll=('Ask us for the date','ESDES shows no closing date on its course pages. Ask us, and apply early for your visa.')))

S('inseec-grande-ecole',short='INSEEC',site='https://www.inseec.com/en/',route='gen-pg',main='management',
 courses=[c('management','Management',1,'Master in Management',dict(engNote='You need at least 79 in TOEFL. You do not need a test if your last degree was taught in English.',note='With a 3-year degree you can join the 4th year, called Master 1. There is an online interview.',src='inseec.com, Dec 2026')),
  c('msba','Business Analytics',3),'MSc International Business Management'],
 career=jobs(92.4,'of the Class of 2025 had a job within 6 months, in its International Business course',[],'inseec.com, Dec 2026'),
 dates=dict(intake='September 2027',url='https://www.inseec.com/en/international-registration-admission/',roll=('Ask us for the date','INSEEC shows no closing date. Its Grande Ecole starts in September, so apply early for your visa.')))

S('jonkoping-international-business-school',short='JIBS',site='https://ju.se/en/',route='gen-pg',main='management',
 courses=[c('management','Management',1,'Master in Leading Change, Organisations and People',dict(engNote='You must prove your English. Ask us which test and score.',note="You need a 3-year degree in business, economics, HR or a subject close to them. At least 30 of its 180 credits must be in business.",src='ju.se, Dec 2026')),
  'Master in Strategic Marketing','Master in Entrepreneurship and Innovation','Master in Digital Business and AI Management'],
 aid=dict(s='By 2 May',t='You can ask for a scholarship until 2 May 2027. You must have applied for the course by then too.'),
 dates=dict(intake='Autumn 2027',url='https://ju.se/en/study-at-ju/application-and-admission.html',rounds=[('Direct application','2027-05-02')]))
