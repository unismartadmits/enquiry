# Batch 16 (last): QS order 301-316. Facts read on the schools' own pages 24 Dec 2026.
# fit: r=[lo,hi] middle 80% | avg (m='median' when it is one) | min = advised or required. No fees, salaries or award amounts.
# dates: rounds with a full date, or roll=(short line, sentence) when the school gives no fixed or no dated deadline.
READ='2026-12-24'
C=[]
def S(slug,**k):C.append((slug,k))
def c(id,n,q=None,full=None,fit=None):return dict(id=id,n=n,q=q,full=full,fit=fit)
def offers(y,p,by,src,when='within 3 months'):return dict(s=f'{round(float(p))}% got offers',big=f'{p}%',t=f'of job seekers in the Class of {y} had an offer {when}',by=by,src=src)
def jobs(p,t,by,src):return dict(s=f'{round(float(p))}% got jobs',big=f'{p}%',t=t,by=by,src=src)



S('clarkson-university',short='Clarkson',site='https://www.clarkson.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'One-Year MBA',dict(eng=dict(ielts=6.5,toefl=80,hard=1,note='This is the lowest score for the whole university.'),workNote='Work is not needed.',note='You get in directly with 3.25 out of 4. With 3.0 you also need 500 in the older GMAT. A GRE is optional. You can finish in as few as 9 months.',src='clarkson.edu, Dec 2026')),
  'MBA in Healthcare Management'],
 career=jobs(100,'was the job placement rate for the Class of 2023',['Amazon','Deloitte','Target','Walt Disney'],'clarkson.edu, Dec 2026'),
 dates=dict(intake='Fall 2027',url='https://www.clarkson.edu/admissions-aid/graduate/how-to-apply',roll=('No fixed date','Clarkson takes applications all year. Say yes by 1 March to be looked at for its early award.')))

S('dominican-university-brennan',short='Brennan',site='https://www.dom.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'MBA',dict(eng=dict(ielts=6,toefl=79,toeflNew=4.5,hard=1,note='This is the lowest score for the whole university.'),note='If you have less than 2.7 out of 4, you can send two letters to support you. A GMAT or GRE is optional. You can finish in as few as 12 months.',src='dom.edu, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://www.dom.edu/admission/international-students/how-apply/graduate-students',rounds=[('For the summer start','2027-03-08'),('For the fall start','2027-06-29')]))

S('hochschule-bremen-international-graduate-center-igc',short='IGC Bremen',site='https://www.graduatecenter.org/en/',route='de-daad',main='mba',
 courses=[c('mba','MBA',0,'MBA in Global Management',dict(eng=dict(ielts=6.5,toefl=90,hard=1,note='A letter that your degree was in English can also work.'),work=dict(min=1),workNote='The work must be after your first degree.',note='You need a degree in business or economics with 210 credits. Many 3-year degrees have less, so ask us first. The course takes 3 semesters.',src='graduatecenter.org and hs-bremen.de, Dec 2026')),
  'MBA in International Tourism Management','International MBA (double degree)'],
 dates=dict(intake='October 2027',url='https://www.graduatecenter.org/en/mba-master/mba-global-management.html',rounds=[('Safe date','2027-03-31'),('Last date on the IGC page','2027-04-30')]))

S('iowa-state-university-ivy',short='Ivy',site='https://www.ivybusiness.iastate.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=dict(ielts=7.5,toefl=81,toeflNew=5,hard=1,note=''),note='You need a GMAT or GRE. The university asks for at least 3.0 out of 4. If you live abroad, apply at least 3 months before classes start.',src='grad-college.iastate.edu, Dec 2026')),
  'Professional MBA','Online MBA'],
 dates=dict(intake='Fall 2027',url='https://www.grad-college.iastate.edu/programs/business_administration',rounds=[('Final date','2027-06-15')]))

S('james-cook-university-school-of-business',short='JCU',site='https://www.jcu.edu.au/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'Master of Business Administration',dict(eng=dict(ielts=6.5,toefl=86,hard=1,note='JCU also needs at least 6.0 in each IELTS part.'),work=dict(min=2),workNote='You must have led people or a team. Without a degree you need 4 years.',note="You need a bachelor's degree. If you live abroad you study in Brisbane, for 1.5 years.",src='jcu.edu.au, Dec 2026'))],
 dates=dict(intake='May 2027',url='https://www.jcu.edu.au/courses-and-study/courses/master-of-business-administration',roll=('3 starts a year','The MBA starts in February, May and September. The course page shows no closing date, so ask us and apply early for your visa.')))

S('james-cook-university-singapore',short='JCU Singapore',site='https://www.jcu.edu.sg/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'Master of Business Administration',dict(eng=dict(ielts=6.5,hard=1,note='JCU also needs at least 6.0 in each IELTS part.'),workNote='With a degree outside business you need 2 years of leading people.',note="You need a bachelor's degree. The course takes 12 months in Singapore. The degree comes from James Cook University in Australia.",src='jcu.edu.sg, Dec 2026')),
  'MBA (Finance)','MBA (Entrepreneurship)'],
 dates=dict(intake='May 2027',url='https://www.jcu.edu.sg/courses-and-study/courses/course/master-of-business-administration',roll=('3 starts a year','The page lists February, May and September. Another line on it says March, July and November. Ask us to check before you plan.')))

S('louisiana-state-university-baton-rouge-ourso',short='Ourso',site='https://www.lsu.edu/business/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Flores Two-Year MBA',dict(eng=dict(ielts=6.5,toefl=79,hard=1,note='This is the lowest score for the whole university.'),workNote='Work is not needed.',note='You need at least 3.0 out of 4, two letters and an interview. Ask us if you need a GMAT. The course takes 22 months.',src='lsu.edu, Dec 2026')),
  'One-Year MBA','Online MBA'],
 dates=dict(intake='Fall 2027',url='https://www.lsu.edu/business/mba/full-time-mba.php',rounds=[('Last date for international','2027-04-15')]))

S('north-carolina-greensboro-bryan',short='Bryan',site='https://bryan.uncg.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'The UNCG MBA',dict(eng=dict(ielts=6.5,toeflNew=4,hard=1,note='This is the lowest score for the whole university.'),workNote='Work is not needed. With less than 5 years you also do an internship.',note='You do not need a GMAT or GRE. Some 3-year degrees from A-rated colleges in India can count. Full-time takes about 21 months.',src='uncg.edu, Dec 2026'))],
 career=jobs(91,'of early career students had a job within 6 months, over 5 years',[],'bryan.uncg.edu, Dec 2026'),
 dates=dict(intake='Fall 2027',url='https://bryan.uncg.edu/programs/masters-programs/the-uncg-mba/admissions/',rounds=[('Priority','2027-03-01'),('Final','2027-06-15')]))

S('oakland-university-school-of-business-administration',short='Oakland',site='https://www.oakland.edu/business/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'MBA',dict(eng=dict(ielts=6.5,toefl=79,toeflNew=4,hard=1,note='This is the lowest score for the whole university.'),note='You can skip the GMAT with 3.2 out of 4, or with 2.75 and 3 years of work. There are 10 areas to focus on, such as finance and business analytics.',src='oakland.edu, Dec 2026')),
  'MS in Business Analytics','MS in IT Management'],
 dates=dict(intake='Fall 2027',url='https://www.oakland.edu/grad/how-to-apply/international-students/',rounds=[('For international','2027-05-01')]))

S('oregon-state',short='Oregon State',site='https://business.oregonstate.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'MBA',dict(eng=dict(ielts=6.5,toeflNew=4,hard=1,note='This is the lowest score for the whole university. The MBA may ask for more.'),workNote='Work is not needed.',note='You need a GMAT or GRE, unless you are allowed to skip it. The shortest plan takes 9 months in Corvallis.',src='oregonstate.edu, Dec 2026'))],
 dates=dict(intake='Fall 2027',url='https://business.oregonstate.edu/programs/graduate/business-administration/faq',rounds=[('For international','2027-06-01'),('US only','2027-08-15')]))

S('saint-louis-university-chaifetz',short='Chaifetz',site='https://www.slu.edu/business/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'One-Year MBA',dict(eng=dict(ielts=6.5,toefl=80,hard=1,note=''),workNote='Work is not needed.',note='A GMAT or GRE is optional. Your degree can be in any subject. The course starts in June and takes 11 months.',src='slu.edu, Dec 2026')),
  'MS in Supply Chain Management','Master of International Business'],
 dates=dict(intake='June 2027',url='https://www.slu.edu/business/graduate/one-year-mba/index.php',roll=('No fixed date','Chaifetz reads applications as they come, and answers in about 2 weeks. The course starts in June, so apply early for your visa.')))

S('south-dakota-beacom',short='Beacom',site='https://www.usd.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'MBA',dict(eng=dict(ielts=6,toefl=79,toeflNew=4,hard=1,note='This is the lowest score for the whole university.'),note='Ask us if you need a GMAT. The campus MBA is in Vermillion. Many focus areas are online only, but finance and economics are on campus too.',src='usd.edu, Dec 2026')),
  'MS in Business Analytics','Master of Professional Accountancy'],
 dates=dict(intake='Fall 2027',url='https://www.usd.edu/Admissions-and-Aid/International-Admissions/Applying-for-International-Graduate-Admission',rounds=[('For international','2027-08-01')]))

S('toronto-metropolitan-university-ted-rogers',short='Ted Rogers',site='https://www.torontomu.ca/mba/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'MBA',dict(eng=dict(ielts=7.5,toefl=100,hard=1,note=''),work=dict(min=2),workNote='Most students have 5 to 7 years.',note='You need a 4-year degree with a B in the last 2 years, and a GMAT or GRE. With a business degree you start in September. With any other degree you start in May.',src='torontomu.ca, Dec 2026')),
  'MSc in Management'],
 dates=dict(intake='September 2027',url='https://www.torontomu.ca/mba/admissions/deadline/',rounds=[('Early','2026-11-09'),('Round 1','2027-01-22'),('Last for international','2027-03-08'),('Canadians only','2027-06-07')]))

S('university-at-albany',short='Albany',site='https://www.albany.edu/business',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(eng=dict(ielts=6.5,toefl=79,toeflNew=4,hard=1,note='This is the lowest score for the whole university.'),note='The 2-year MBA needs a GMAT. The 1-year MBA is for people with a business degree from an AACSB school, with at least 3.4 out of 4.',src='albany.edu, Dec 2026')),
  'Online MBA'],
 dates=dict(intake='Fall 2027',url='https://www.albany.edu/business/programs/mba-master-business-administration',rounds=[('To ask for an assistantship','2027-02-15'),('Final','2027-06-15')]))

S('university-of-kansas',short='Kansas',site='https://business.ku.edu/',route='us-direct',main='mba',
 courses=[c('mba','MBA',0,'Full-Time MBA',dict(gpa=dict(avg4=3.3),gmatOld=dict(avg=600),engNote='You need a TOEFL, IELTS or PTE test from the last 2 years. Ask us for the exact score.',work=dict(avg=2),note='You may skip the GMAT with a degree in business, engineering, maths or a close subject and 3.0 out of 4. The course takes 16 months.',src='business.ku.edu, Dec 2026')),
  'MS in Business Analytics'],
 career=jobs(95,'had a job within 3 months',[],'business.ku.edu, Dec 2026'),
 dates=dict(intake='Fall 2027',url='https://business.ku.edu/graduate-programs/full-time-mba/apply',rounds=[('Scholarship priority','2027-02-01'),('Safe date, international','2027-05-01'),('Last for international','2027-05-15'),('US only','2027-08-01')]))

S('university-of-new-brunswick',short='UNB',site='https://www.unb.ca/',route='gen-pg',main='mba',
 courses=[c('mba','MBA',0,'MBA (Fredericton)',dict(gmat=dict(min=515),eng=dict(ielts=7,hard=1,note='UNB also needs at least 6.5 in each IELTS part.'),workNote='Work is liked, but not needed.',note='You need a B average, or 3.0 out of 4.3. The Saint John campus has its own MBA. It wants 2 years of work.',src='unb.ca, Dec 2026')),
  'MBA (Saint John)','Online MBA'],
 dates=dict(intake='September 2027',url='https://www.unb.ca/fredericton/management/grad/mba/admission.html',rounds=[('For international','2027-03-31'),('Canadians only','2027-06-30')]))
