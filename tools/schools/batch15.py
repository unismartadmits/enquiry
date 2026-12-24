# Batch 15: QS order 281-300. Facts read on the schools' own pages 24 Dec 2026.
# fit: r=[lo,hi] middle 80% | avg (m='median' when it is one) | min = advised or required. No fees, salaries or award amounts.
# dates: rounds with a full date, or roll=(short line, sentence) when the school gives no fixed or no dated deadline.
READ='2026-12-24'
C=[]
def S(slug,**k):C.append((slug,k))
def c(id,n,q=None,full=None,fit=None):return dict(id=id,n=n,q=q,full=full,fit=fit)
def offers(y,p,by,src,when='within 3 months'):return dict(s=f'{round(float(p))}% got offers',big=f'{p}%',t=f'of job seekers in the Class of {y} had an offer {when}',by=by,src=src)
def jobs(p,t,by,src):return dict(s=f'{round(float(p))}% got jobs',big=f'{p}%',t=t,by=by,src=src)



VN='You can apply without an English test. You must show a B2 level before you join.'
VF="A 3-year degree is fine if at least a third of it is in business, economics, law or maths. You need at least 70% marks. There is a letter and an online written test."
S('venice-school-of-management',short='Venice',site='https://www.unive.it/web/en/',route='gen-pg',main='management',
 courses=[c('management','Management',1,'Master in International Management',dict(engNote=VN,note=VF,src='unive.it, Dec 2026')),
  c('finance','Finance',2,'Master in Global Accounting and Finance',dict(engNote=VN,note=VF,src='unive.it, Dec 2026'))],
 dates=dict(intake='Autumn 2027',url='https://apply.unive.it/courses/course/651-ma-international-management',roll=('Opens in March','Venice opens one call in March 2027 and one in June 2027 for the 2027/28 year. The closing dates are not out yet. The March call is safer for your visa.')))

S('goethe-business-school',short='Goethe',site='https://www.goethe-business-school.de/en/',route='de-daad',main='finance',
 courses=[c('finance','Finance',2,'Master in Finance',dict(engNote='You need a TOEFL, IELTS or similar test at a good B2 level, from the last 2 years.',work=dict(min=1),workNote='The work must be in finance, after your degree.',note="You need a degree of 210 credits. If yours is smaller, up to 30 credits can come from work. The page does not ask for a GMAT.",src='goethe-business-school.de, Dec 2026')),
  'Master in Global Finance and Economics'],
 dates=dict(intake='Next class',url='https://www.goethe-business-school.de/en/master-programs/master-in-finance/application',roll=('Closed for India','The date for students from India was 30 November 2026. Ask us about the next class, and be ready to apply early.')))

S('griffith-business-school',short='Griffith',site='https://www.griffith.edu.au/',route='gen-pg',main='finance',
 courses=[c('finance','Finance',2,'Master of Finance',dict(eng=dict(ielts=6.5,hard=1,note=''),note='It takes 1, 1.5 or 2 years. That depends on what you studied before, so ask us which one fits you.',src="Griffith's 2026 guide, read Dec 2026")),
  'Master of Business'],
 dates=dict(intake='July 2027',url='https://www.griffith.edu.au/apply/international',roll=('Apply by mid-April','Griffith takes applications all year. It advises mid-April for the July start, mid-July for the November start and mid-November for the March start.')))

WT=dict(ielts=6.5,toefl=79,toeflNew=4.5,hard=1,note='')
WN='You need at least 3.0 out of 4. With 3.0 or more you can ask to skip the GMAT.'
S('west-texas-a-m-university',short='West Texas A&M',site='https://www.wtamu.edu/',route='us-direct',main='finance',
 courses=[c('finance','Finance',2,'MS in Finance and Economics',dict(eng=WT,note=WN,src='wtamu.edu, Dec 2026')),
  c('msba','Business Analytics',3,'MS in Computer Information Systems and Business Analytics',dict(eng=WT,note=WN,src='wtamu.edu, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://www.wtamu.edu/student-support/international-student-services/Applicants/international-application-dates.html',rounds=[('Last date for international','2027-06-15'),('US only','2027-08-01')]))

S('ajman-university',short='Ajman',site='https://www.ajman.ac.ae/en',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'MBA',dict(eng=dict(ielts=6,hard=1,note='With 5.5 you may get in with conditions.'),work=dict(min=3),note='You need at least 3.0 out of 4. With 2.5 to 2.99 you may get in with conditions. A degree from outside the UAE must be recognised by its ministry. You can focus on HR, finance or digital marketing.',src='ajman.ac.ae, Dec 2026')),
  'MBA in Human Resources Management'],
 dates=dict(intake='Fall 2027',url='https://www.ajman.ac.ae/en/admissions/graduate/admissions-requirements',roll=('Ask us for the date','Ajman shows no closing date on its admission pages. Ask us, and start early because your degree needs UAE papers.')))

S('brock-goodman',short='Goodman',site='https://brocku.ca/goodman/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'MBA',dict(eng=dict(ielts=6.5,toefl=88,hard=1,note='Goodman also needs at least 6.0 in each IELTS part. If you score less, you may take extra English courses first.'),workNote='Work is liked, but not needed.',note='You need a 4-year degree with at least 75% in the last 2 years. A GMAT or GRE is needed, but some students can skip it. You can add a paid work term of 4 to 12 months.',src='brocku.ca, Dec 2026')),
  'MSc in Management'],
 dates=dict(intake='September 2027',url='https://brocku.ca/programs/graduate/mba/',rounds=[('For international','2027-03-01')]))

S('curtin-business-school',short='Curtin',site='https://www.curtin.edu.au/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'Master of Business Administration',dict(engNote='You must show good English. Ask us which test and score Curtin wants.',work=dict(min=3),note="You need a related bachelor's degree and an interview. The course is in Perth city and takes about 15 to 18 months.",src='curtin.edu.au, Dec 2026')),
  'MBA (Advanced)'],
 dates=dict(intake='Trimester 2, 2027',url='https://www.curtin.edu.au/study/offering/course-pg-master-of-business-administration--mc-busadm/',rounds=[('Trimester 1','2026-12-31'),('Trimester 2','2027-04-15'),('Trimester 3','2027-08-12')]))

S('dalhousie-university',short='Dalhousie',site='https://www.dal.ca/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'Corporate Residency MBA',dict(eng=dict(ielts=7.5,toefl=102,toeflNew=5,hard=1,note=''),workNote='Work is not needed. The course is for people with 5 years or less.',note='You need a 4-year degree with a B average, or 3.0 out of 4.3, in the last 2 years. The course takes 23 months and has a paid 8-month job inside it.',src='dal.ca, Dec 2026')),
  'MSc in Business','Master of Management','Career Advance MBA'],
 career=jobs(91,'of job seekers in the Class of 2023 had a job within 6 months',[],'dal.ca, Dec 2026'),
 dates=dict(intake='June 2028',url='https://www.dal.ca/program-guides/masters-business-administration-corporate-residency.html',roll=('2027 is closed','The last date for students from abroad for June 2027 was 12 December 2026. The next class for you is June 2028, so start by autumn 2027.')))

S('international-business-academy-of-switzerland-ibas',short='IBAS',site='https://ibas.edu.eu/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'MBA',dict(eng=dict(ielts=6,hard=1,note="You can also take the school's own English test at C1 level."),note="You need a bachelor's degree. The MBA takes 14 to 24 months, and City University Malaysia gives you a degree too. It can be online or in Thalwil, Switzerland. The student visa is for ages 18 to 30.",src='ibas.edu.eu, Dec 2026'))],
 dates=dict(intake='Any month',url='https://ibas.edu.eu/masters-programs/mba-master-of-business-administration-program-in-collaboration-with-aeu/',roll=('Starts every month','The MBA starts every month, so there is no single closing date. A Swiss student visa takes at least 2 to 3 months.')))

S('saskatchewan-edwards',short='Edwards',site='https://edwards.usask.ca/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'MBA',dict(gmatOld=dict(min=500),eng=dict(ielts=6.5,toefl=86,toeflNew=4.5,hard=1,note='You also need at least 6.0 in each IELTS part.'),workNote='You can apply straight after your degree. Some work helps.',note='You need at least 70% in your last 2 years. Edwards says a GMAT of 550 or more is a strong score. A 3-year degree may be looked at. You can add an 8-month internship.',src='usask.ca, Dec 2026')),
  'MSc in Management'],
 dates=dict(intake='September 2027',url='https://edwards.usask.ca/mba/',rounds=[('For international','2027-03-31'),('Canadians only','2027-06-15')]))

S('texas-tech-rawls',short='Rawls',site='https://www.depts.ttu.edu/rawlsbusiness/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'On-Campus MBA',dict(eng=dict(ielts=6.5,toefl=79,hard=1,note=''),workNote='The course is made for new graduates and people early in their career.',note='You need a GMAT, but there is no lowest score. With 3.75 out of 4 you can skip it. The course takes 12 or 24 months.',src='ttu.edu, Dec 2026')),
  'STEM MBA','MS in Information Systems'],
 dates=dict(intake='Fall 2027',url='https://www.depts.ttu.edu/rawlsbusiness/graduate/mba/on-campus/',rounds=[('Advised if you live abroad','2027-01-15'),('Final','2027-07-01')]))

S('university-of-sharjah',short='Sharjah',site='https://www.sharjah.ac.ae/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'MBA',dict(eng=dict(ielts=6,toefl=79,hard=1,note=''),workNote='Sharjah likes 2 or more years of work.',note='You need at least 3.0 out of 4. With 2.5 to 2.99 you may get in with conditions.',src='sharjah.ac.ae, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://www.sharjah.ac.ae/Admissions/Masters-Degree',roll=('Fall is not open yet','The last window ran from 5 October to 12 November 2026 and is closed. The MBA also starts in fall. Ask us when that window opens.')))

S('wilfrid-laurier-lazaridis',short='Lazaridis',site='https://www.wlu.ca/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=dict(ielts=7,toefl=100,hard=1,note='This is what Laurier usually asks for.'),workNote='The full-time MBA does not need work.',note='You need a B in your final year, from a 3-year or 4-year degree. You must also show number skills: a statistics course, 2 years of such work, or at least 525 in the new GMAT.',src='wlu.ca, Dec 2026')),
  'Full-Time MBA with Co-op','MSc in Management','MSc in Management Analytics'],
 career=jobs(97,'of its co-op students got a work term in the last 2 years',[],'wlu.ca, Dec 2026'),
 dates=dict(intake='September 2027',url='https://www.wlu.ca/programs/business-and-economics/graduate/business-administration-mba/index.html',roll=('Ask us for the date','We could not read a clear closing date on its MBA pages. Ask us, and apply early for your visa.')))

S('al-ain-university',short='Al Ain',site='https://aau.ac.ae/en',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'MBA',dict(eng=dict(ielts=5,hard=1,note=''),note="You need a bachelor's degree in business or close to it, and the UAE ministry must recognise it. You can focus on business analytics, healthcare or project management.",src='aau.ac.ae, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://aau.ac.ae/en/admission/graduate/graduate-admissions',roll=('Ask us for the date','Al Ain shows no closing date on its admission page. Ask us, and start early because your degree needs UAE papers.')))

S('american-university-in-dubai',short='AUD',site='https://www.aud.edu/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'MBA',dict(eng=dict(ielts=6.5,toefl=79,hard=1,note=''),workNote='AUD likes at least 2 years of work.',note='You need at least 3.0 out of 4. You can give a GMAT score or do an interview. The course takes about 2 years, and you can focus on finance, management or marketing.',src='aud.edu, Dec 2026'))],
 dates=dict(intake='May 2027',url='https://www.aud.edu/admissions/graduate/graduate-admissions/',roll=('Ask us for the date','Classes start on 11 January, 11 May and 7 July 2027, and again in fall. We could not find a closing date for master’s students.')))

S('american-university-of-ras-al-khaimah-aurak',short='AURAK',site='https://aurak.ac.ae/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'MBA',dict(eng=dict(ielts=6,toefl=79,hard=1,note=''),workNote='The MBA is for people with 0 to 5 years of work.',note='You need at least 2.5 out of 4 in a business degree. With another degree you also need a business certificate or diploma. There is an interview. The course takes 1 year.',src='aurak.ac.ae, Dec 2026')),
  'Executive MBA'],
 dates=dict(intake='Fall 2027',url='https://aurak.ac.ae/admissions/entry-criteria/important-dates',roll=('Starts in fall','The MBA starts in fall and in January. The 2027 dates are not out yet. For fall 2025 the last date was 15 September.')))

S('arkansas-walton',short='Walton',site='https://walton.uark.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=dict(ielts=6.5,toeflNew=4,hard=1,note='This is the lowest score for the whole university.'),workNote='Walton likes people with full-time work.',note='You need a GMAT or GRE if all your study was outside the US. The course takes 1 year.',src='uark.edu, Dec 2026')),
  'Master of Applied Business Analytics'],
 career=jobs(94,'had a job within 90 days',['Walmart','Tyson Foods','PepsiCo','Deloitte'],'walton.uark.edu, Dec 2026'),
 dates=dict(intake='Fall 2027',url='https://walton.uark.edu/graduate-programs/apply.php',rounds=[('For international','2027-02-15'),('Final, if seats are left','2027-06-01')]))

S('ashland-university',short='Ashland',site='https://www.ashland.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'MBA',dict(eng=dict(ielts=6.5,toefl=79,toeflNew=4,hard=1,note=''),workNote='2 years is asked for. With 3.0 out of 4 you can have less.',note='You need at least 2.75 out of 4 with 2 years of work. Ashland may let you in with conditions if you have less. No GMAT is asked for.',src='ashland.edu, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://www.ashland.edu/international-admissions',roll=('Ask us for the date','Ashland shows no closing date for its MBA. It says to check your visa waiting time first, so apply early.')))

LB=dict(engNote='You must pass an English test. Ask us for the exact score.',note='You need at least 2.75 out of 4. A GMAT or GRE was not needed for 2026. For a 3-year degree from India, the university decides case by case.',src='csulb.edu, Dec 2026')
S('california-state-university-long-beach-college-of-business',short='Long Beach',site='https://www.csulb.edu/college-of-business',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Day-Time MBA',LB),'MS in Financial Analytics','MS in Marketing Analytics','MS in Information Systems','MS in Accountancy'],
 dates=dict(intake='Fall 2027',url='https://www.csulb.edu/cob-graduate-programs/application-deadlines',rounds=[('For international','2027-03-15'),('US only','2027-06-01')]))

S('carleton-sprott',short='Sprott',site='https://sprott.carleton.ca/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'Professional MBA',dict(engNote='You must show good English. Ask us for the exact score.',work=dict(min=5),workNote='You must have led or managed people.',note='You need a 4-year degree with a B average. You can finish online maths lessons, or show at least 515 in the new GMAT. Classes are on some Fridays and Saturdays for 16 months.',src='carleton.ca, Dec 2026')),
  'Online MBA'],
 dates=dict(intake='September 2027',url='https://sprott.carleton.ca/pmba/pmba-admissions/',rounds=[('For international','2027-03-01'),('Canadians only','2027-05-01')]))
