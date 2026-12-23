# Batch 9: QS order 161-180. Facts read on the schools' own pages 24 Dec 2026.
# fit: r=[lo,hi] middle 80% | avg (m='median' when it is one) | min = advised or required. No fees, salaries or award amounts.
# dates: rounds with a full date, or roll=(short line, sentence) when the school gives no fixed or no dated deadline.
READ='2026-12-24'
C=[]
def S(slug,**k):C.append((slug,k))
def c(id,n,q=None,full=None,fit=None):return dict(id=id,n=n,q=q,full=full,fit=fit)
def offers(y,p,by,src,when='within 3 months'):return dict(s=f'{round(float(p))}% got offers',big=f'{p}%',t=f'of job seekers in the Class of {y} had an offer {when}',by=by,src=src)
def jobs(p,t,by,src):return dict(s=f'{round(float(p))}% got jobs',big=f'{p}%',t=t,by=by,src=src)


S('sydney-business-school-university-of-wollongong',short='Wollongong',site='https://www.uow.edu.au/',route='gen-pg',main='marketing',
 courses=[c('finance','Finance',2),
  c('msba','Business Analytics',3,'Master of Business Analytics',dict(eng=dict(ielts=6.5,hard=1,note='Wollongong also needs at least 6.0 in each IELTS part.'),note="You need a bachelor's degree in any subject, with an average equal to 50% in Australia.",src='uow.edu.au, Dec 2026')),
  c('marketing','Marketing',4),'Master of Supply Chain Management','Master of International Business'],
 dates=dict(intake='August 2027',url='https://www.uow.edu.au/study/international/apply/',roll=('4 months before','Wollongong advises students from abroad to apply at least 4 months before classes start. In 2027 they start on 8 February, 17 May and 23 August.')))

BC=dict(ielts=7.5,toefl=100,toeflNew=5,hard=1,note='')
S('boston-college-carroll',short='Carroll',site='https://www.bc.edu/bc-web/schools/carroll-school.html',route='us-direct',main='finance',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.28),gmat=dict(avg=584),gmatOld=dict(avg=650),eng=BC,work=dict(avg=3.7),note='The average GRE total was 314. These are the averages for the Class of 2028. You need a degree equal to a 4-year US degree.',src='bc.edu, Dec 2026')),
  c('finance','Finance',2,'MS in Finance',dict(gpa=dict(avg4=3.58),gmat=dict(avg=644),eng=BC,workNote='The class has under 1 year of full-time work on average.',note='The average GRE total was 319. These are the averages for the class that started in fall 2026. You need a degree equal to a 4-year US degree.',src='bc.edu, Dec 2026')),
  'MS in Accounting','Part-Time MBA'],
 career=dict(s='87% got jobs',big='87%',t='of job seekers in the MBA Class of 2025 accepted a job offer',by=[],src='bc.edu, Dec 2026'),
 aid=dict(s='Based on merit',t='Carroll gives scholarships based on merit to strong applicants for its finance course.'),
 dates=dict(intake='August 2027',url='https://www.bc.edu/bc-web/schools/carroll-school/graduate/admission.html',rounds=['2026-10-13',('Round 2, best for international','2027-01-12'),('Round 3, best for international','2027-03-09'),'2027-05-11','2027-06-08']))

BE=dict(ielts=6.5,hard=1,note='Brunel also needs at least 6.0 in each IELTS part.')
S('brunel-business-school',short='Brunel',site='https://www.brunel.ac.uk/',route='uk-direct',main='supply-chain',
 courses=[c('mba','MBA',0),c('management','Management',1,'Management MSc',dict(eng=BE,note='Brunel asks for a 2:2 honours degree. You do not need work experience.',src='brunel.ac.uk, Dec 2026')),
  c('finance','Finance',2),c('msba','Business Analytics',3),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'Global Supply Chain Management MSc',dict(eng=BE,note='Brunel asks for a 2:2 honours degree.',src='brunel.ac.uk, Dec 2026')),
  'International Business and Entrepreneurship MSc'],
 aid=dict(s='For abroad',t="Brunel has a Vice Chancellor's award for postgraduate students from abroad, and an academic excellence scholarship."),
 dates=dict(intake='September 2027',url='https://www.brunel.ac.uk/study/applicants/postgraduate-courses-how-to-apply/postgraduate-courses',rounds=[('Date Brunel advises','2027-07-16')]))

S('manitoba-asper',short='Asper',site='https://umanitoba.ca/asper/',route='gen-pg',main='supply-chain',
 courses=[c('mba','MBA',0,'MBA',dict(gmatOld=dict(min=550),eng=dict(ielts=7,toefl=100,hard=1,note='Asper also needs at least 6.0 in each IELTS part, or 20 in each TOEFL part.'),work=dict(min=2),note='A 3-year degree is fine. Asper asks for 3.0 on its own scale of 4.5. The MBA starts in August and January.',src='umanitoba.ca, Dec 2026')),
  c('finance','Finance',2),
  c('supply-chain','Supply Chain',5,'Master of Supply Chain Management and Logistics',dict(gmatOld=dict(min=550),eng=dict(ielts=6.5,hard=1,note='Asper also needs at least 6.0 in each IELTS part.'),note='Asper asks for 3.0 on its own scale of 4.5, over your last two years. Your GMAT maths part should be in the 60th percentile or better.',src='umanitoba.ca, Dec 2026'))],
 dates=dict(intake='August 2027',url='https://umanitoba.ca/graduate-studies/admissions/programs-of-study/supply-chain-management-and-logistics-mscm',roll=('Apply months early','Asper looks at applications as they come in and starts this course once a year, in August. It advises students from abroad to apply many months early.')))

S('smu-cox',short='Cox',site='https://www.smu.edu/cox',route='us-direct',main='msba',
 courses=[c('mba','MBA',0,'Two-Year MBA',dict(work=dict(min=2),workNote='Most students have 3 to 6 years.',engNote='You can send a TOEFL or IELTS. Cox does not show a lowest score, so ask us.',note='A GMAT or GRE is optional. Cox accepts a 3-year degree.',src='smu.edu, Dec 2026')),
  c('finance','Finance',2,'MS in Finance',dict(engNote='A TOEFL or IELTS is optional for this course.',note='A GMAT or GRE is optional too.',src='smu.edu, Dec 2026')),
  c('msba','Business Analytics',3,'MS in Business Analytics',dict(engNote='Cox does not show an English score for this course, so ask us.',note='A GMAT or GRE is optional for all its MBA and master\'s courses.',src='smu.edu, Dec 2026')),
  'MS in AI in Business','MS in Energy Management'],
 career=dict(s='82% on track',big='82%',t='of business analytics graduates got the job or study place they wanted within 6 months',by=[],src='smu.edu, 2025 report, Dec 2026'),
 aid=dict(s='By 12 January',t='Cox gives priority for scholarships to those who apply in the first two rounds. After that it depends on what is left.'),
 dates=dict(intake='Fall 2027',url='https://www.smu.edu/cox/business-degrees/masters-programs/ms-business-analytics/admissions/deadlines',rounds=['2026-10-13','2027-01-12','2027-03-09','2027-04-20','2027-05-25']))

S('worcester-polytechnic-institute-foisie',short='WPI',site='https://www.wpi.edu/',route='us-direct',main='supply-chain',
 courses=[c('management','Management',1),
  c('msba','Business Analytics',3,'MS in Business Analytics',dict(engNote='You need an English test. Ask us for the exact score.',note='A GMAT or GRE is not needed.',src='wpi.edu, Dec 2026')),
  c('supply-chain','Supply Chain',5,'MS in Operations and Supply Chain Analytics',dict(eng=dict(ielts=7,toefl=90,hard=1,note=''),note="WPI asks for a bachelor's degree in any subject, with more than 3.0 out of 4. You can study on campus or online.",src='wpi.edu, Dec 2026')),
  'MBA','MBA in Analytics'],
 dates=dict(intake='Fall 2027',url='https://www.wpi.edu/admissions/graduate/application-requirements',roll=('Advised by 15 June','WPI takes applications all year. For business analytics it asks students from abroad to apply by 15 June for fall, or by 6 November for spring.')))

UI=dict(ielts=6.5,toefl=80,hard=1,note='This is the lowest score for the whole university. It also needs 6.0 in each IELTS part.')
S('university-of-illinois-chicago',short='UIC',site='https://business.uic.edu/',route='us-direct',main='msba',
 courses=[c('finance','Finance',2,'MS in Finance'),
  c('msba','Business Analytics',3,'MS in Business Analytics',dict(eng=UI,note='A GMAT or GRE is optional, and 3.0 out of 4 or better is advised. You need some databases, programming and statistics first. UIC says a 3-year degree is mostly not enough by itself.',src='uic.edu, Dec 2026')),
  c('marketing','Marketing',4,'MS in Marketing')],
 aid=dict(s='Ask about it',t='UIC Business gives scholarships to master\'s students. A good GMAT or GRE can help, even though it is optional.'),
 dates=dict(intake='Fall 2027',url='https://business.uic.edu/graduate/admissions/',roll=('Ask us for the date','UIC does not show a 2027 closing date for students from abroad on its business pages yet.')))

LH='You need proof of English. Lehigh does not show the score on its business pages, so ask us.'
S('lehigh-university',short='Lehigh',site='https://business.lehigh.edu/',route='us-direct',main='msba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(engNote=LH,note='A GMAT or GRE is optional. The MBA closes on 1 May.',src='business.lehigh.edu, Dec 2026')),
  c('management','Management',1,'MS in Management',dict(engNote=LH,note='A GMAT or GRE is optional.',src='business.lehigh.edu, Dec 2026')),
  c('msba','Business Analytics',3,'MS in Business Analytics',dict(engNote=LH,note='A GMAT or GRE is optional.',src='business.lehigh.edu, Dec 2026')),
  'FLEX MBA','Executive MBA'],
 dates=dict(intake='Fall 2027',url='https://business.lehigh.edu/academics/graduate/masters-programs/ms-business-analytics/admissions-information',rounds=['2026-10-15','2027-01-15','2027-04-01',('Round 4, last for international','2027-05-15'),('Final, US only','2027-06-01')]))

S('rice-jones',short='Rice',site='https://business.rice.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.46),gmatOld=dict(avg=694),greV=dict(avg=157),greQ=dict(avg=159),work=dict(avg=5.4),engNote='Rice does not show an English score on its MBA pages, so ask us.',note='These are averages over three classes, 2026 to 2028. You need a GMAT or GRE, and some waivers are given. Your degree must equal a 4-year US degree.',src='business.rice.edu, Dec 2026')),
  'Professional MBA','Hybrid MBA','Online MBA','Executive MBA'],
 aid=dict(s='Rounds 1 and 2',t='Rice gives priority for merit scholarships to full applications sent in the first two rounds.'),
 dates=dict(intake='Fall 2027',url='https://business.rice.edu/mba-admissions/guide',rounds=['2026-10-16','2027-01-06',('Round 3, last for international','2027-03-31'),('Round 4, US only','2027-06-01')]))

FG=dict(engNote='You need an IELTS, TOEFL, PTE or Duolingo test. Ask us for the exact score.',note='A GMAT or GRE is optional for most master\'s courses here.',src='gabelli.fordham.edu, Dec 2026')
S('fordham-gabelli',short='Gabelli',site='https://www.fordham.edu/gabelli-school-of-business/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(work=dict(r=[4,6]),engNote='Ask us for the English score. Fordham\'s own page needs a login.',note='The course takes 2 years, with day and evening classes.',src='gabelli.fordham.edu, Dec 2026')),
  c('management','Management',1,'MS in Management',FG),c('finance','Finance',2,'MS in Finance',FG),c('msba','Business Analytics',3,'MS in Business Analytics',FG),
  'MS in Marketing Intelligence','MS in Accounting','MS in Applied Statistics and Decision-Making','MS in Information Technology','MS in Media Management','MS in Quantitative Finance','MS in Taxation'],
 aid=dict(s='Based on merit',t='Fordham gives scholarships based on merit. Applying in an early round helps.'),
 dates=dict(intake='Fall 2027',url='https://digital.gabelli.fordham.edu/viewbooks/mba-program/',roll=('Ask us for the date','We could not open Fordham\'s own page with the 2027 closing dates. Please ask us before you plan.')))

DE=dict(ielts=6.5,toefl=80,hard=1,note='You do not need a test if your degree was fully in English.')
S('denver-daniels',short='Daniels',site='https://daniels.du.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Denver MBA',dict(eng=DE,work=dict(min=2),note='A GMAT or GRE is optional.',src='daniels.du.edu, Dec 2026')),
  c('msba','Business Analytics',3,'MS in Business Analytics',dict(eng=DE,workNote='You do not need work experience.',note='A GMAT or GRE is optional. The course starts in September and March, and takes any degree subject.',src='daniels.du.edu, Dec 2026')),
  'Professional MBA','Executive MBA'],
 career=jobs(94,'of business analytics graduates worked full time within 6 months',[],'daniels.du.edu, Dec 2026'),
 aid=dict(s='Automatic',t='Daniels looks at every accepted business analytics student for scholarships. There is no extra form.'),
 dates=dict(intake='Fall 2027',url='https://daniels.du.edu/denver-mba/admissions',rounds=[('Next deadline','2027-02-01'),('The one after','2027-03-15')]))

S('hhl-leipzig-graduate-school-of-management',short='HHL',site='https://www.hhl.de/',route='de-daad',main='management',
 courses=[c('mba','MBA',0,'Full-time MBA',dict(eng=dict(ielts=7,toefl=90,toeflNew=5,hard=1,note='You do not need a test if your degree was in English.'),work=dict(min=2),workNote='The class average is 7 years.',note="You need a bachelor's degree in any subject, and a GMAT, GRE or HHL's own entry test.",src='hhl.de, Dec 2026')),
  c('management','Management',1,'Master in Management',dict(engNote='You need proof of English. This course page does not show the score, so ask us.',workNote='You need at least 3 months of related work.',note="You need a business-related bachelor's degree, and a GMAT, GRE or HHL's own entry test.",src='hhl.de, Dec 2026')),
  'Master in Finance','Master in Entrepreneurship'],
 career=dict(s='See 2024 jobs',big='50%',t='of Master in Management graduates started in consulting in 2024',by=[],src='hhl.de, Dec 2026'),
 aid=dict(s='For strong ones',t='HHL gives scholarships to outstanding and driven applicants. Ask early, because its reductions for early applications end on 31 March.'),
 dates=dict(intake='September 2027',url='https://www.hhl.de/application-full-time-mba-program/',rounds=[('Early 1','2026-11-30'),('Early 2','2027-01-31'),('Early 3','2027-03-31'),('Last date if you need a visa','2027-05-31'),('EU students only','2027-06-30')]))

RO=dict(engNote='The course is taught in English. Rome Business School shows no fixed score, so ask us.',note='It looks at your studies, your experience and your reasons, and then you have an interview.',src='romebusinessschool.com, Dec 2026')
S('rome-business-school',short='Rome',site='https://romebusinessschool.com/',route='gen-pg',main='supply-chain',
 courses=[c('mba','MBA',0,'MBA',RO),c('management','Management',1,'Global Master in International Management',RO),c('finance','Finance',2,'International Master in Finance',RO),
  c('msba','Business Analytics',3),c('marketing','Marketing',4,'International Master in Marketing and Sales',RO),
  c('supply-chain','Supply Chain',5,'International Master in Supply Chain Management and Logistics',RO),
  'International MBA','International Master in Data Science','International Master in Artificial Intelligence','International Master in Project Management','International Master in Digital Marketing for the AI Transformation','International Master in Entrepreneurship and Innovation','Global Master in Fashion and Luxury Management'],
 career=jobs(98,'is the placement rate the school shows for its MBA',[],'romebusinessschool.com, Dec 2026'),
 aid=dict(s='7 kinds',t='Rome Business School lists seven kinds of scholarship, such as academic excellence and early enrolment. They get harder to win closer to the start.'),
 dates=dict(intake='April 2027',url='https://romebusinessschool.com/specialized-master-in-supply-chain-management-logistics/',roll=('Until places are full','Rome Business School shows no closing date. Its courses start in April 2027 and places are limited, so apply early for your visa.')))

CI=dict(eng=dict(ielts=7,toefl=90,toeflNew=4.5,hard=1,note=''),note='A GMAT or GRE is optional, and 3.0 out of 4 or more is competitive. A 3-year degree needs a WES check.',src='business.uc.edu, Dec 2026')
S('cincinnati-lindner',short='Lindner',site='https://www.business.uc.edu/',route='us-direct',main='marketing',
 courses=[c('mba','MBA',0,'The Lindner MBA',CI),c('finance','Finance',2,'MS in Finance',CI),c('msba','Business Analytics',3,'MS in Business Analytics',CI),c('marketing','Marketing',4,'MS in Marketing',CI),
  'MS in AI Management','MS in Accounting','MS in Applied Economics','MS in Human Resources','MS in Information Systems','MS in Taxation'],
 aid=dict(s='Automatic',t='Lindner looks at every full-time applicant for merit awards. Rounds 1 and 2 give the best chance.'),
 dates=dict(intake='Fall 2027',url='https://www.business.uc.edu/future-students/admissions-requirements/graduate/application-deadlines.html',rounds=['2026-10-15','2027-01-15',('Round 3, best for international','2027-03-15'),'2027-05-15','2027-07-01']))

EM=dict(engNote='You need an English certificate at B2 level.',note='With a 3-year degree you start in March, with 6 extra months of basics. With a 4-year degree you can start in October.',src='emlv.fr, Dec 2026')
S('emlv-business-school',short='EMLV',site='https://www.emlv.fr/en/',route='gen-pg',main='marketing',
 courses=[c('mba','MBA',0,'MBA',dict(eng=dict(ielts=6,hard=1,note='You do not need a test if your degree was in English.'),work=dict(min=3),workNote='Internships do not count.',note="You need a bachelor's degree of at least 3 years.",src='emlv.fr, Dec 2026')),
  c('mim','Management',1,'Master in Management'),c('msba','Business Analytics',3,'MSc Digital Business Analytics'),
  c('marketing','Marketing',4,'MSc in Marketing & Digital Communication',EM),c('supply-chain','Supply Chain',5),
  'MSc International Business','MSc Luxury & Innovation Management'],
 dates=dict(intake='October 2027',url='https://www.emlv.fr/en/programmes/msc-marketing-digital-communication/',roll=('Ask us for the date','EMLV shows no closing date. Its MSc courses start on 1 March and 1 October 2027.')))

PB=dict(eng=dict(ielts=6,toefl=80,hard=1,note=''),note="You need a bachelor's degree of 3 or 4 years, and may have a 30-minute online interview.",src='psbedu.paris, Dec 2026')
S('paris-school-of-business',short='PSB',site='https://www.psbedu.paris/en',route='gen-pg',main='supply-chain',
 courses=[c('mba','MBA',0,'Full-time MBA',dict(eng=PB['eng'],workNote='You need 12 months of work in the field if your degree is in another subject.',note="You need a bachelor's degree in a related subject.",src='psbedu.paris, Dec 2026')),
  c('mim','Management',1),c('finance','Finance',2,'MSc International Finance',PB),c('msba','Business Analytics',3,'MSc AI, Business Analytics & Cybersecurity',PB),
  c('marketing','Marketing',4,'MSc Marketing Analytics & Data Intelligence',PB),c('supply-chain','Supply Chain',5,'MSc Supply Chain Management',PB),
  'MSc International Management & Business Development','MSc Luxury & Fashion Management','MSc Arts & Cultural Management','MSc Hospitality Management'],
 aid=dict(s='Write a letter',t='PSB gives merit scholarships for excellent marks and strong activities. Send a one-page request letter with your application.'),
 dates=dict(intake='October 2027',url='https://www.psbedu.paris/en/international/faq-future-students',roll=('First come, first served','PSB has no fixed closing date and gives places in the order people apply. Its MSc courses in English start in October and February.')))

UB=dict(ielts=5.5,toefl=46,hard=1,note='With IELTS 6.0 or more you do not need extra English lessons.')
S('united-international-business-schools',short='UIBS',site='https://www.uibs.org/',route='gen-pg',main='management',
 courses=[c('mba','MBA',0,'MBA',dict(eng=UB,work=dict(min=3),workNote='There is another MBA for people with 0 to 3 years of work.',note="You need a bachelor's degree or equal.",src='uibs.org, Dec 2026')),
  c('management','Management',1,fit=dict(eng=UB,note="You need a bachelor's degree or equal. If it is not in business, you may need an entry test and some basic courses.",src='uibs.org, Dec 2026')),
  c('finance','Finance',2),c('marketing','Marketing',4),c('supply-chain','Supply Chain',5)],
 aid=dict(s='A limited number',t='UIBS has a few scholarships for full-time students, based on need and merit. They are not open at every campus. You write a separate letter.'),
 dates=dict(intake='Fall 2027',url='https://www.uibs.org/admission/',roll=('Open all year','UIBS has no closing date and up to 8 starts a year. If you need a visa, it advises you to apply about 3 months before.')))

UT='You need an English test, such as IELTS. Ask us for the exact score.'
S('tasmanian-school-of-business-and-economics',short='Tasmania',site='https://www.utas.edu.au/',route='gen-pg',main='supply-chain',
 courses=[c('mba','MBA',0,'MBA (Global)',dict(engNote=UT,note='You can study in Hobart, Melbourne or Sydney. Ask us which marks you need from India.',src='utas.edu.au, Dec 2026')),
  c('supply-chain','Supply Chain',5,'Master of Global Logistics and Supply Chain Management',dict(engNote=UT,note='You study in Launceston or online. Ask us which marks you need from India.',src='utas.edu.au, Dec 2026'))],
 aid=dict(s='Yes, for merit',t='Tasmania has an International Merit Scholarship and an Aurora Excellence Scholarship, among others.'),
 dates=dict(intake='Semester 2, 2027',url='https://www.utas.edu.au/study/apply/international-students',roll=('5 months before','Most courses here have no closing date. Tasmania advises you to apply at least 5 months before the semester starts if you live abroad.')))

S('universite-paris-dauphine-psl',short='Dauphine',site='https://dauphine.psl.eu/en',route='gen-pg',main='management',
 courses=[c('management','Management',1,"Master's in International Business",dict(engNote='You need a TOEFL, IELTS or GMAT if English is not your first language. There is no fixed score, but a TOEFL of 92 is needed for study abroad.',workNote='You need some time abroad and a first work experience.',note="For year 1 you need a bachelor's degree, best in management or economics. For year 2 you need 4 years of study.",src='dauphine.psl.eu, Dec 2026'))],
 dates=dict(intake='September 2027',url='https://dauphine.psl.eu/en/training/masters-degrees/management-and-organization/2nd-year-of-masters-degree-international-business-and-nct-projects/admissions',roll=('By 23 February','Dauphine shows two dates for 2027, 14 January and 23 February, and does not say what each one means. Be ready by 14 January and finish before 23 February.')))

BT={'100':55,'h100':': at least 55%, in a degree of 3 years or more.','src':"Brighton's guide for India"}
BI=dict(ielts=6.5,hard=1,note='Brighton also needs at least 5.5 in each IELTS part.')
S('brighton-business-school',short='Brighton',site='https://www.brighton.ac.uk/',route='uk-direct',main='supply-chain',
 courses=[c('management','Management',1,'Management MSc',dict(gpa=BT,eng=BI,note='Brighton asks for a 2:2 honours degree in any subject.',src='brighton.ac.uk, Dec 2026')),
  c('finance','Finance',2),c('marketing','Marketing',4),
  c('supply-chain','Supply Chain',5,'Supply Chain Management MSc',dict(gpa=BT,eng=BI,note='Brighton asks for a good honours degree. A lot of management experience can count instead.',src='brighton.ac.uk, Dec 2026'))],
 aid=dict(s='For abroad',t='Brighton has Vice-Chancellor international scholarships. Ask us which ones are open for your start date.'),
 dates=dict(intake='September 2027',url='https://www.brighton.ac.uk/international/applying-here/how-to-apply/application-process/index.aspx',roll=('2 months before','Brighton asks students from abroad to apply at least 2 months before the course starts. Courses start in September and January.')))
