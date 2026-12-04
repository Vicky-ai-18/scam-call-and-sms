import feedparser
import random


class AwarenessModule:
    """Scam awareness and education module"""
    
    def __init__(self):
        self.scam_tips = self.load_scam_tips()
        self.quiz_questions = self.load_quiz_questions()
    
    def load_scam_tips(self):
        """Load scam prevention tips"""
        return [
            {
                'title': 'Never Share OTP',
                'description': 'Banks and legitimate organizations will NEVER ask for your OTP, PIN, or CVV. These are meant only for you.',
                'icon': '🔐'
            },
            {
                'title': 'Verify Before Clicking Links',
                'description': 'Always verify the sender before clicking any links. Hover over links to see the actual URL.',
                'icon': '🔗'
            },
            {
                'title': 'Too Good to Be True',
                'description': 'If an offer seems too good to be true (lottery wins, free gifts), it probably is a scam.',
                'icon': '🎁'
            },
            {
                'title': 'Check Official Websites',
                'description': 'Always use official websites and apps. Scammers create fake websites that look real.',
                'icon': '🌐'
            },
            {
                'title': 'No Urgent Demands',
                'description': 'Scammers create urgency ("act now", "last chance"). Legitimate organizations give you time.',
                'icon': '⏰'
            },
            {
                'title': 'Verify Caller Identity',
                'description': 'If someone claims to be from your bank, hang up and call the official number yourself.',
                'icon': '📞'
            },
            {
                'title': 'Government Schemes',
                'description': 'Real government schemes never ask for processing fees or advance payments.',
                'icon': '🏛️'
            },
            {
                'title': 'Protect Personal Info',
                'description': 'Never share Aadhaar, PAN, bank account details via SMS, call, or suspicious emails.',
                'icon': '🛡️'
            },
            {
                'title': 'Check Spelling & Grammar',
                'description': 'Scam messages often have spelling mistakes and poor grammar.',
                'icon': '✍️'
            },
            {
                'title': 'Report Scams',
                'description': 'Report scams to cybercrime.gov.in or call 1930 (National Cyber Crime Helpline).',
                'icon': '🚨'
            }
        ]
    
    def load_quiz_questions(self):
        """Load quiz questions for awareness"""
        return [
            {
                'question': 'You receive an SMS saying you won a lottery you never entered. What should you do?',
                'options': [
                    'Call the number immediately to claim',
                    'Share your bank details to receive the prize',
                    'Ignore and delete the message',
                    'Forward it to friends'
                ],
                'correct': 2,
                'explanation': 'This is a classic lottery scam. You cannot win a lottery you never entered. Delete such messages immediately.'
            },
            {
                'question': 'A caller claims to be from your bank and asks for your OTP. What should you do?',
                'options': [
                    'Share the OTP to verify your account',
                    'Hang up and call your bank on the official number',
                    'Ask them to call back later',
                    'Share only the first 3 digits'
                ],
                'correct': 1,
                'explanation': 'Banks NEVER ask for OTP. Hang up immediately and call your bank using the official number on their website or card.'
            },
            {
                'question': 'You get an SMS with a link saying your KYC is pending. What should you do?',
                'options': [
                    'Click the link and update immediately',
                    'Ignore it completely',
                    'Contact your bank through official channels to verify',
                    'Share the link with family'
                ],
                'correct': 2,
                'explanation': 'Never click links in SMS. If you receive such a message, contact your bank directly using official channels to verify.'
            },
            {
                'question': 'Which of these is a red flag for scam messages?',
                'options': [
                    'Proper grammar and spelling',
                    'Urgent action required immediately',
                    'Official company email address',
                    'Clear contact information'
                ],
                'correct': 1,
                'explanation': 'Scammers create urgency to pressure you into acting without thinking. Legitimate organizations give you time.'
            },
            {
                'question': 'You receive a call about a government scheme offering money. They ask for a processing fee. What should you do?',
                'options': [
                    'Pay the fee to get the benefit',
                    'Negotiate for a lower fee',
                    'Recognize it as a scam and report it',
                    'Ask for a discount'
                ],
                'correct': 2,
                'explanation': 'Real government schemes NEVER ask for processing fees or advance payments. This is a scam. Report it to cybercrime.gov.in.'
            },
            {
                'question': 'What should you NEVER share over phone or SMS?',
                'options': [
                    'Your name',
                    'Your city',
                    'OTP, PIN, CVV, or password',
                    'Your email address'
                ],
                'correct': 2,
                'explanation': 'Never share OTP, PIN, CVV, passwords, or any sensitive authentication information over phone, SMS, or email.'
            },
            {
                'question': 'You receive an SMS saying your parcel is stuck at customs. Pay ₹2000 to release it. What is this?',
                'options': [
                    'Legitimate customs procedure',
                    'A scam - customs doesn\'t work this way',
                    'A special offer',
                    'Normal delivery process'
                ],
                'correct': 1,
                'explanation': 'This is a common scam. Customs duties are paid through official channels, not via SMS links. Courier companies don\'t ask for money via SMS.'
            },
            {
                'question': 'How can you verify if a website is legitimate?',
                'options': [
                    'It has good graphics',
                    'Check for HTTPS and verify the domain name carefully',
                    'It loads quickly',
                    'It has a contact form'
                ],
                'correct': 1,
                'explanation': 'Check for HTTPS (padlock icon) and carefully verify the domain name. Scammers create fake websites with similar-looking URLs.'
            }
        ]
    
    def get_random_tips(self, count=5):
        """Get random scam prevention tips"""
        return random.sample(self.scam_tips, min(count, len(self.scam_tips)))
    
    def get_quiz(self, count=5):
        """Get random quiz questions"""
        return random.sample(self.quiz_questions, min(count, len(self.quiz_questions)))
    
    def get_scam_news(self):
        """Fetch latest scam news from RSS feeds"""
        news_items = []
        
        # RSS feeds for scam/cyber security news
        feeds = [
            'https://www.cert-in.org.in/RSS/Advisory.xml',
            'https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx'
        ]
        
        try:
            for feed_url in feeds:
                try:
                    feed = feedparser.parse(feed_url)
                    for entry in feed.entries[:3]:  # Get top 3 from each feed
                        news_items.append({
                            'title': entry.get('title', 'No title'),
                            'link': entry.get('link', '#'),
                            'published': entry.get('published', 'Unknown date'),
                            'summary': entry.get('summary', '')[:200] + '...'
                        })
                except Exception as e:
                    print(f"Error fetching feed {feed_url}: {e}")
                    continue
        except Exception as e:
            print(f"Error in get_scam_news: {e}")
        
        # If no news fetched, return placeholder
        if not news_items:
            news_items = [
                {
                    'title': 'Stay Alert: New SMS Scams on the Rise',
                    'link': '#',
                    'published': 'Recent',
                    'summary': 'Cybercriminals are using sophisticated SMS scams targeting bank customers. Always verify before sharing any information.'
                },
                {
                    'title': 'RBI Warning: Beware of Fake KYC Messages',
                    'link': '#',
                    'published': 'Recent',
                    'summary': 'Reserve Bank of India warns customers about fake KYC update messages. Never click links in such messages.'
                }
            ]
        
        return news_items[:6]  # Return max 6 news items
    
    def check_quiz_answer(self, question_index, selected_option):
        """Check if quiz answer is correct"""
        if question_index >= len(self.quiz_questions):
            return None
        
        question = self.quiz_questions[question_index]
        is_correct = selected_option == question['correct']
        
        return {
            'is_correct': is_correct,
            'correct_answer': question['correct'],
            'explanation': question['explanation']
        }
