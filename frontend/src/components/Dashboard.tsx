import React, { useState, useEffect } from 'react';

interface Agent {
  id: string;
  name: string;
  role: string;
  status: string;
  budget_used: number;
  budget_monthly: number;
}

interface Stats {
  company_id: string;
  company_name: string;
  mission: string;
  total_agents: number;
  active_agents: number;
  total_tasks: number;
  completed_tasks: number;
  in_progress_tasks: number;
  budget_monthly: number;
  budget_used: number;
  budget_remaining: number;
  total_executions: number;
  avg_task_cost: number;
  agents: Agent[];
}

const Dashboard: React.FC<{ companyId: string }> = ({ companyId }) => {
  const [stats, setStats] = useState<Stats | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const response = await fetch(`http://localhost:3100/api/stats/${companyId}`);
        const data = await response.json();
        setStats(data);
      } catch (error) {
        console.error('Failed to fetch stats:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchStats();
    const interval = setInterval(fetchStats, 5000);
    return () => clearInterval(interval);
  }, [companyId]);

  if (loading) return <div className="p-8">Loading...</div>;
  if (!stats) return <div className="p-8">No company found</div>;

  const budgetPercentage = (stats.budget_used / stats.budget_monthly) * 100;

  return (
    <div className="p-8 bg-gray-50 min-h-screen">
      <div className="mb-8">
        <h1 className="text-4xl font-bold text-gray-900">{stats.company_name}</h1>
        <p className="text-lg text-gray-600 mt-2">{stats.mission}</p>
      </div>

      <div className="grid grid-cols-4 gap-4 mb-8">
        <div className="bg-white p-6 rounded-lg shadow">
          <p className="text-gray-600 text-sm">Active Agents</p>
          <p className="text-3xl font-bold text-blue-600">{stats.active_agents}/{stats.total_agents}</p>
        </div>
        <div className="bg-white p-6 rounded-lg shadow">
          <p className="text-gray-600 text-sm">Tasks Completed</p>
          <p className="text-3xl font-bold text-green-600">{stats.completed_tasks}</p>
        </div>
        <div className="bg-white p-6 rounded-lg shadow">
          <p className="text-gray-600 text-sm">Budget Used</p>
          <p className="text-3xl font-bold text-orange-600">${stats.budget_used.toFixed(2)}</p>
        </div>
        <div className="bg-white p-6 rounded-lg shadow">
          <p className="text-gray-600 text-sm">Remaining</p>
          <p className="text-3xl font-bold text-purple-600">${stats.budget_remaining.toFixed(2)}</p>
        </div>
      </div>

      <div className="bg-white p-6 rounded-lg shadow mb-8">
        <h3 className="text-lg font-semibold mb-4">Budget Usage</h3>
        <div className="w-full bg-gray-200 rounded-full h-4">
          <div 
            className="bg-blue-600 h-4 rounded-full transition-all"
            style={{ width: `${Math.min(budgetPercentage, 100)}%` }}
          ></div>
        </div>
        <p className="text-sm text-gray-600 mt-2">{budgetPercentage.toFixed(1)}% used</p>
      </div>

      <div className="bg-white p-6 rounded-lg shadow">
        <h3 className="text-lg font-semibold mb-4">Team Members</h3>
        <table className="w-full">
          <thead>
            <tr className="border-b">
              <th className="text-left py-3 px-4 font-semibold">Name</th>
              <th className="text-left py-3 px-4 font-semibold">Role</th>
              <th className="text-left py-3 px-4 font-semibold">Status</th>
              <th className="text-left py-3 px-4 font-semibold">Budget Used</th>
              <th className="text-left py-3 px-4 font-semibold">Budget Limit</th>
            </tr>
          </thead>
          <tbody>
            {stats.agents.map(agent => (
              <tr key={agent.id} className="border-b hover:bg-gray-50">
                <td className="py-3 px-4">{agent.name}</td>
                <td className="py-3 px-4">{agent.role}</td>
                <td className="py-3 px-4">
                  <span className={`px-3 py-1 rounded-full text-xs font-semibold ${
                    agent.status === 'active' ? 'bg-green-100 text-green-800' : 'bg-gray-100 text-gray-800'
                  }`}>
                    {agent.status}
                  </span>
                </td>
                <td className="py-3 px-4">${agent.budget_used.toFixed(2)}</td>
                <td className="py-3 px-4">${agent.budget_monthly.toFixed(2)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};

export default Dashboard;
