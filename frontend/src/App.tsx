import React, { useState, useEffect } from 'react';
import Dashboard from './components/Dashboard';
import CompanyForm from './components/CompanyForm';
import AgentForm from './components/AgentForm';
import TaskForm from './components/TaskForm';

interface Company {
  id: string;
  name: string;
  mission: string;
  description: string;
  budget_monthly: number;
  budget_used: number;
}

const API_URL = 'http://localhost:3100';

function App() {
  const [companies, setCompanies] = useState<Company[]>([]);
  const [selectedCompany, setSelectedCompany] = useState<string | null>(null);
  const [activeTab, setActiveTab] = useState<'dashboard' | 'agents' | 'tasks'>('dashboard');
  const [showCompanyForm, setShowCompanyForm] = useState(false);
  const [showAgentForm, setShowAgentForm] = useState(false);
  const [showTaskForm, setShowTaskForm] = useState(false);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchCompanies();
  }, []);

  const fetchCompanies = async () => {
    try {
      const response = await fetch(`${API_URL}/api/companies`);
      const data = await response.json();
      setCompanies(data);
      if (data.length > 0 && !selectedCompany) {
        setSelectedCompany(data[0].id);
      }
    } catch (error) {
      console.error('Failed to fetch companies:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleCompanyCreated = () => {
    setShowCompanyForm(false);
    fetchCompanies();
  };

  const handleAgentCreated = () => {
    setShowAgentForm(false);
  };

  const handleTaskCreated = () => {
    setShowTaskForm(false);
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-100 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <p className="mt-4 text-gray-600">Loading...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-100">
      {/* Header */}
      <nav className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-2xl font-bold text-gray-900">Paperclip CrewAI</h1>
              <p className="text-sm text-gray-500">Autonomous AI Company Management</p>
            </div>
            
            <div className="flex items-center space-x-4">
              {companies.length > 0 && (
                <select 
                  className="px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  value={selectedCompany || ''}
                  onChange={(e) => setSelectedCompany(e.target.value)}
                >
                  {companies.map(company => (
                    <option key={company.id} value={company.id}>
                      {company.name}
                    </option>
                  ))}
                </select>
              )}
              
              <button
                onClick={() => setShowCompanyForm(true)}
                className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition"
              >
                + New Company
              </button>
            </div>
          </div>
        </div>
      </nav>

      {/* Tabs */}
      {selectedCompany && (
        <div className="bg-white border-b">
          <div className="max-w-7xl mx-auto px-4">
            <div className="flex space-x-8">
              <button
                onClick={() => setActiveTab('dashboard')}
                className={`py-4 px-2 border-b-2 font-medium text-sm transition ${
                  activeTab === 'dashboard'
                    ? 'border-blue-600 text-blue-600'
                    : 'border-transparent text-gray-500 hover:text-gray-700'
                }`}
              >
                Dashboard
              </button>
              <button
                onClick={() => setActiveTab('agents')}
                className={`py-4 px-2 border-b-2 font-medium text-sm transition ${
                  activeTab === 'agents'
                    ? 'border-blue-600 text-blue-600'
                    : 'border-transparent text-gray-500 hover:text-gray-700'
                }`}
              >
                Agents
              </button>
              <button
                onClick={() => setActiveTab('tasks')}
                className={`py-4 px-2 border-b-2 font-medium text-sm transition ${
                  activeTab === 'tasks'
                    ? 'border-blue-600 text-blue-600'
                    : 'border-transparent text-gray-500 hover:text-gray-700'
                }`}
              >
                Tasks
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 py-8">
        {!selectedCompany ? (
          <div className="text-center py-12">
            <div className="text-gray-400 mb-4">
              <svg className="mx-auto h-12 w-12" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" />
              </svg>
            </div>
            <h3 className="text-lg font-medium text-gray-900 mb-2">No companies yet</h3>
            <p className="text-gray-600 mb-4">Create your first AI company to get started</p>
            <button
              onClick={() => setShowCompanyForm(true)}
              className="px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition"
            >
              Create Company
            </button>
          </div>
        ) : (
          <>
            {activeTab === 'dashboard' && <Dashboard companyId={selectedCompany} />}
            
            {activeTab === 'agents' && (
              <div>
                <div className="flex justify-between items-center mb-6">
                  <h2 className="text-2xl font-bold text-gray-900">Agents</h2>
                  <button
                    onClick={() => setShowAgentForm(true)}
                    className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition"
                  >
                    + Add Agent
                  </button>
                </div>
                <AgentList companyId={selectedCompany} />
              </div>
            )}
            
            {activeTab === 'tasks' && (
              <div>
                <div className="flex justify-between items-center mb-6">
                  <h2 className="text-2xl font-bold text-gray-900">Tasks</h2>
                  <button
                    onClick={() => setShowTaskForm(true)}
                    className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition"
                  >
                    + Create Task
                  </button>
                </div>
                <TaskList companyId={selectedCompany} />
              </div>
            )}
          </>
        )}
      </div>

      {/* Modals */}
      {showCompanyForm && (
        <CompanyForm
          onClose={() => setShowCompanyForm(false)}
          onSuccess={handleCompanyCreated}
        />
      )}
      
      {showAgentForm && selectedCompany && (
        <AgentForm
          companyId={selectedCompany}
          onClose={() => setShowAgentForm(false)}
          onSuccess={handleAgentCreated}
        />
      )}
      
      {showTaskForm && selectedCompany && (
        <TaskForm
          companyId={selectedCompany}
          onClose={() => setShowTaskForm(false)}
          onSuccess={handleTaskCreated}
        />
      )}
    </div>
  );
}

// Agent List Component
const AgentList: React.FC<{ companyId: string }> = ({ companyId }) => {
  const [agents, setAgents] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchAgents();
    const interval = setInterval(fetchAgents, 5000);
    return () => clearInterval(interval);
  }, [companyId]);

  const fetchAgents = async () => {
    try {
      const response = await fetch(`${API_URL}/api/companies/${companyId}/agents`);
      const data = await response.json();
      setAgents(data);
    } catch (error) {
      console.error('Failed to fetch agents:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div className="text-center py-8">Loading agents...</div>;

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      {agents.map(agent => (
        <div key={agent.id} className="bg-white rounded-lg shadow p-6">
          <div className="flex items-start justify-between mb-4">
            <div>
              <h3 className="text-lg font-semibold text-gray-900">{agent.name}</h3>
              <p className="text-sm text-gray-500">{agent.role}</p>
            </div>
            <span className={`px-3 py-1 rounded-full text-xs font-semibold ${
              agent.status === 'active' ? 'bg-green-100 text-green-800' : 'bg-gray-100 text-gray-800'
            }`}>
              {agent.status}
            </span>
          </div>
          
          <p className="text-sm text-gray-600 mb-4">{agent.description}</p>
          
          <div className="space-y-2 text-sm">
            <div className="flex justify-between">
              <span className="text-gray-500">Provider:</span>
              <span className="font-medium">{agent.provider}</span>
            </div>
            <div className="flex justify-between">
              <span className="text-gray-500">Model:</span>
              <span className="font-medium">{agent.model}</span>
            </div>
            <div className="flex justify-between">
              <span className="text-gray-500">Budget Used:</span>
              <span className="font-medium">${agent.budget_used.toFixed(2)} / ${agent.budget_monthly.toFixed(2)}</span>
            </div>
          </div>
          
          <div className="mt-4">
            <div className="w-full bg-gray-200 rounded-full h-2">
              <div 
                className="bg-blue-600 h-2 rounded-full transition-all"
                style={{ width: `${Math.min((agent.budget_used / agent.budget_monthly) * 100, 100)}%` }}
              ></div>
            </div>
          </div>
        </div>
      ))}
    </div>
  );
};

// Task List Component
const TaskList: React.FC<{ companyId: string }> = ({ companyId }) => {
  const [tasks, setTasks] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchTasks();
    const interval = setInterval(fetchTasks, 5000);
    return () => clearInterval(interval);
  }, [companyId]);

  const fetchTasks = async () => {
    try {
      const response = await fetch(`${API_URL}/api/companies/${companyId}/tasks`);
      const data = await response.json();
      setTasks(data);
    } catch (error) {
      console.error('Failed to fetch tasks:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div className="text-center py-8">Loading tasks...</div>;

  const getStatusColor = (status: string) => {
    const colors: any = {
      open: 'bg-gray-100 text-gray-800',
      assigned: 'bg-blue-100 text-blue-800',
      in_progress: 'bg-yellow-100 text-yellow-800',
      completed: 'bg-green-100 text-green-800',
      blocked: 'bg-red-100 text-red-800'
    };
    return colors[status] || 'bg-gray-100 text-gray-800';
  };

  return (
    <div className="space-y-4">
      {tasks.map(task => (
        <div key={task.id} className="bg-white rounded-lg shadow p-6">
          <div className="flex items-start justify-between mb-4">
            <div className="flex-1">
              <h3 className="text-lg font-semibold text-gray-900 mb-2">{task.title}</h3>
              <p className="text-sm text-gray-600">{task.description}</p>
            </div>
            <span className={`px-3 py-1 rounded-full text-xs font-semibold ml-4 ${getStatusColor(task.status)}`}>
              {task.status}
            </span>
          </div>
          
          <div className="flex items-center justify-between text-sm">
            <div className="flex space-x-4">
              {task.assigned_agent_id && (
                <span className="text-gray-500">
                  Assigned to agent
                </span>
              )}
              {task.cost > 0 && (
                <span className="text-gray-500">
                  Cost: ${task.cost.toFixed(4)}
                </span>
              )}
            </div>
            <span className="text-gray-400">
              {new Date(task.created_at).toLocaleDateString()}
            </span>
          </div>
          
          {task.result && (
            <div className="mt-4 p-4 bg-gray-50 rounded border border-gray-200">
              <p className="text-sm text-gray-700">{task.result}</p>
            </div>
          )}
        </div>
      ))}
    </div>
  );
};

export default App;
