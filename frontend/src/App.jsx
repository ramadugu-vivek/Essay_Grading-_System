import React, { useState, useEffect } from 'react';
// This is a simplified App component combining routing and state for demonstration
// In a full build, this would be split into multiple files.

const App = () => {
    const [user, setUser] = useState(null);
    const [page, setPage] = useState('landing');
    const [darkMode, setDarkMode] = useState(false);

    useEffect(() => {
        if (darkMode) document.documentElement.classList.add('dark');
        else document.documentElement.classList.remove('dark');
    }, [darkMode]);

    return (
        <div className={`min-h-screen ${darkMode ? 'dark bg-slate-900 text-white' : 'bg-slate-50 text-slate-900'}`}>
            <Navbar user={user} setPage={setPage} setUser={setUser} darkMode={darkMode} setDarkMode={setDarkMode} />

            <main className="container mx-auto px-4 py-8">
                {page === 'landing' && <Landing setPage={setPage} />}
                {page === 'login' && <Login setUser={setUser} setPage={setPage} />}
                {page === 'student-dashboard' && <StudentDashboard user={user} setPage={setPage} />}
                {page === 'teacher-dashboard' && <TeacherDashboard user={user} setPage={setPage} />}
                {page === 'submit-essay' && <EssaySubmission user={user} setPage={setPage} />}
            </main>
        </div>
    );
};

const Navbar = ({ user, setPage, setUser, darkMode, setDarkMode }) => (
    <nav className="glass sticky top-0 z-50 w-full px-6 py-4 flex justify-between items-center">
        <div className="flex items-center space-x-2 cursor-pointer" onClick={() => setPage('landing')}>
            <div className="w-10 h-10 bg-indigo-600 rounded-lg flex items-center justify-center text-white font-bold text-xl">A</div>
            <span className="text-xl font-bold gradient-text">AutoGrade AI</span>
        </div>

        <div className="flex items-center space-x-6">
            <button onClick={() => setDarkMode(!darkMode)} className="p-2 rounded-full hover:bg-slate-200 dark:hover:bg-slate-800 transition-colors">
                {darkMode ? '🌙' : '☀️'}
            </button>

            {user ? (
                <>
                    <span className="font-medium">Hi, {user.full_name}</span>
                    <button onClick={() => { setUser(null); setPage('landing'); }} className="text-slate-500 hover:text-red-500 font-medium">Logout</button>
                </>
            ) : (
                <button onClick={() => setPage('login')} className="bg-indigo-600 hover:bg-indigo-700 text-white px-6 py-2 rounded-full font-semibold transition-all shadow-lg hover:shadow-indigo-500/30">
                    Get Started
                </button>
            )}
        </div>
    </nav>
);

const Landing = ({ setPage }) => (
    <div className="flex flex-col items-center text-center mt-20">
        <h1 className="text-6xl font-extrabold mb-6">Grade Essays with <span className="gradient-text">Precision</span></h1>
        <p className="text-xl text-slate-600 dark:text-slate-400 max-w-2xl mb-10">
            The world's most advanced AI-powered automated essay grading system. Instant feedback, structural analysis, and professional-grade scoring at your fingertips.
        </p>
        <div className="flex space-x-4">
            <button onClick={() => setPage('login')} className="bg-indigo-600 hover:bg-indigo-700 text-white px-8 py-4 rounded-2xl font-bold text-lg shadow-xl hover:scale-105 transition-all">
                Student Portal
            </button>
            <button onClick={() => setPage('login')} className="bg-white dark:bg-slate-800 border-2 border-indigo-600 text-indigo-600 dark:text-indigo-400 px-8 py-4 rounded-2xl font-bold text-lg hover:bg-indigo-50 dark:hover:bg-slate-700 transition-all">
                Teacher Access
            </button>
        </div>

        <div className="mt-20 grid grid-cols-1 md:grid-cols-3 gap-8 w-full max-w-5xl">
            <FeatureCard icon="⚡" title="Instant Scoring" desc="Get your grade in seconds using our advanced NLP engine." />
            <FeatureCard icon="📊" title="Deep Analysis" desc="Detailed breakdown of grammar, coherence, and vocabulary." />
            <FeatureCard icon="🧠" title="AI Feedback" desc="Personalized suggestions powered by state-of-the-art AI models." />
        </div>
    </div>
);

const FeatureCard = ({ icon, title, desc }) => (
    <div className="glass p-8 rounded-3xl text-left hover:shadow-2xl transition-all hover:-translate-y-2 border border-slate-200 dark:border-slate-800">
        <div className="text-4xl mb-4">{icon}</div>
        <h3 className="text-xl font-bold mb-2">{title}</h3>
        <p className="text-slate-600 dark:text-slate-400">{desc}</p>
    </div>
);

// Stub components for other pages
const Login = ({ setUser, setPage }) => (
    <div className="max-w-md mx-auto glass p-10 rounded-3xl shadow-2xl mt-12">
        <h2 className="text-3xl font-bold mb-6 text-center">Welcome Back</h2>
        <div className="space-y-4">
            <input type="email" placeholder="Email Address" className="w-full p-4 rounded-xl bg-slate-100 dark:bg-slate-800 border-none outline-none focus:ring-2 focus:ring-indigo-500" />
            <input type="password" placeholder="Password" className="w-full p-4 rounded-xl bg-slate-100 dark:bg-slate-800 border-none outline-none focus:ring-2 focus:ring-indigo-500" />
            <div className="flex gap-4">
                <button onClick={() => { setUser({ full_name: 'Student Demo', role: 'student' }); setPage('student-dashboard'); }} className="flex-1 bg-indigo-600 text-white py-4 rounded-xl font-bold hover:bg-indigo-700">Login as Student</button>
                <button onClick={() => { setUser({ full_name: 'Teacher Demo', role: 'teacher' }); setPage('teacher-dashboard'); }} className="flex-1 bg-slate-800 text-white py-4 rounded-xl font-bold hover:bg-slate-900">Login as Teacher</button>
            </div>
        </div>
    </div>
);

const StudentDashboard = ({ user, setPage }) => (
    <div className="space-y-8">
        <div className="flex justify-between items-center">
            <h2 className="text-3xl font-bold">Student Dashboard</h2>
            <button onClick={() => setPage('submit-essay')} className="bg-indigo-600 text-white px-6 py-3 rounded-xl font-bold">+ New Submission</button>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            <StatsCard label="Essays Submitted" value="12" icon="📝" />
            <StatsCard label="Average Score" value="84%" icon="📈" />
            <StatsCard label="Rank in Class" value="#4" icon="🏆" />
        </div>
        <div className="glass p-8 rounded-3xl">
            <h3 className="text-xl font-bold mb-4">Recent Submissions</h3>
            <table className="w-full">
                <thead>
                    <tr className="text-left border-b border-slate-200 dark:border-slate-800">
                        <th className="py-4">Title</th>
                        <th className="py-4">Date</th>
                        <th className="py-4">Score</th>
                        <th className="py-4">Status</th>
                    </tr>
                </thead>
                <tbody>
                    <tr className="border-b border-slate-100 dark:border-slate-800/50">
                        <td className="py-4 font-medium">The Impact of AI on Modern Education</td>
                        <td className="py-4 text-slate-500">Oct 24, 2023</td>
                        <td className="py-4 font-bold text-green-500">92/100</td>
                        <td className="py-4"><span className="bg-green-100 text-green-700 px-3 py-1 rounded-full text-xs font-bold uppercase">Graded</span></td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
);

const StatsCard = ({ label, value, icon }) => (
    <div className="glass p-6 rounded-2xl flex items-center space-x-6">
        <div className="text-4xl">{icon}</div>
        <div>
            <p className="text-slate-500 text-sm font-medium">{label}</p>
            <p className="text-3xl font-bold">{value}</p>
        </div>
    </div>
);

const TeacherDashboard = ({ user, setPage }) => (
    <div className="space-y-8">
        <h2 className="text-3xl font-bold">Teacher Dashboard</h2>
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
            <StatsCard label="Total Students" value="45" icon="👥" />
            <StatsCard label="Pending Review" value="8" icon="⏳" />
            <StatsCard label="Class Avg" value="76" icon="📊" />
            <StatsCard label="Low Performers" value="3" icon="⚠️" />
        </div>
        <div className="glass p-8 rounded-3xl">
            <h3 className="text-xl font-bold mb-4">All Submissions</h3>
            <table className="w-full">
                <thead>
                    <tr className="text-left border-b border-slate-200 dark:border-slate-800">
                        <th className="py-4">Student</th>
                        <th className="py-4">Essay Title</th>
                        <th className="py-4">AI Score</th>
                        <th className="py-4">Action</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td className="py-4 font-medium">John Doe</td>
                        <td className="py-4">Climate Change Ethics</td>
                        <td className="py-4 font-bold">88</td>
                        <td className="py-4">
                            <button className="text-indigo-600 font-bold hover:underline">Review & Override</button>
                        </td>
                    </tr>
                </tbody>
            </table>
        </div>
    </div>
);

const EssaySubmission = ({ user, setPage }) => {
    const [wordCount, setWordCount] = useState(0);
    const [content, setContent] = useState('');

    const handleContentChange = (e) => {
        const text = e.target.value;
        setContent(text);
        setWordCount(text.trim().split(/\s+/).filter(w => w.length > 0).length);
    };

    return (
        <div className="max-w-4xl mx-auto space-y-6">
            <header className="flex justify-between items-end">
                <div>
                    <h2 className="text-3xl font-bold">Submit New Essay</h2>
                    <p className="text-slate-500">Refine your thoughts and get instant feedback.</p>
                </div>
                <div className={`font-bold px-4 py-2 rounded-lg ${wordCount < 150 ? 'bg-orange-100 text-orange-600' : 'bg-green-100 text-green-600'}`}>
                    {wordCount} / 150 words
                </div>
            </header>

            <div className="space-y-4">
                <input type="text" placeholder="Essay Title" className="w-full p-4 rounded-xl glass border-none focus:ring-2 focus:ring-indigo-500 text-xl font-bold" />
                <input type="text" placeholder="Topic / Prompt" className="w-full p-4 rounded-xl glass border-none focus:ring-2 focus:ring-indigo-500" />
                <textarea
                    placeholder="Start typing your essay here..."
                    className="w-full h-96 p-6 rounded-2xl glass border-none focus:ring-2 focus:ring-indigo-500 resize-none overflow-y-auto"
                    value={content}
                    onChange={handleContentChange}
                ></textarea>
                <div className="flex justify-end space-x-4">
                    <button onClick={() => setPage('student-dashboard')} className="px-8 py-4 font-bold text-slate-500">Cancel</button>
                    <button className="px-8 py-4 bg-indigo-600 text-white rounded-2xl font-bold shadow-lg hover:shadow-indigo-500/30 transition-all hover:-translate-y-1">
                        Submit for Grading
                    </button>
                </div>
            </div>
        </div>
    );
};

export default App;
