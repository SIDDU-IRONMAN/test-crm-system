import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';
import apiClient from '../api/client';
import { Users, Briefcase, IndianRupee, ClipboardList, CheckCircle, Plus, LifeBuoy } from 'lucide-react';
import TaskModal from '../components/TaskModal';

interface Task {
  id: string;
  title: string;
  due_date: string;
  is_completed: boolean;
}

interface Ticket {
  id: string;
  subject: string;
  status: string;
  priority: string;
}

interface AnalyticsData {
  deals_by_stage: { name: string; value: number }[];
  tickets_by_status: { name: string; value: number }[];
  summary: {
    total_contacts: number;
    total_deals: number;
    won_revenue: number;
  };
}

const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042', '#8884d8'];

const Dashboard: React.FC = () => {
  const [data, setData] = useState<AnalyticsData | null>(null);
  const [loading, setLoading] = useState(true);
  const [isTaskModalOpen, setIsTaskModalOpen] = useState(false);
  const [tasks, setTasks] = useState<Task[]>([]);
  const [tickets, setTickets] = useState<Ticket[]>([]);

  const fetchDashboard = async () => {
    try {
      const [analyticsRes, tasksRes, ticketsRes] = await Promise.all([
        apiClient.get('/analytics/dashboard'),
        apiClient.get('/tasks/'),
        apiClient.get('/tickets/')
      ]);
      setData(analyticsRes.data);
      setTasks(tasksRes.data.slice(0, 5));
      setTickets(ticketsRes.data.slice(0, 5));
    } catch (err) {
      console.error('Failed to fetch dashboard', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchDashboard();
  }, []);

  if (loading) return <div className="text-center py-10">Loading insights...</div>;

  const stats = [
    { label: 'Total Contacts', value: data?.summary.total_contacts || 0, icon: Users, color: 'text-blue-600', bg: 'bg-blue-50', path: '/contacts' },
    { label: 'Active Deals', value: data?.summary.total_deals || 0, icon: Briefcase, color: 'text-green-600', bg: 'bg-green-50', path: '/deals' },
    { label: 'Won Revenue', value: `₹${data?.summary.won_revenue.toLocaleString() || 0}`, icon: IndianRupee, color: 'text-purple-600', bg: 'bg-purple-50', path: '/deals' },
    { label: 'Open Tickets', value: data?.tickets_by_status.find(t => t.name === 'Open')?.value || 0, icon: ClipboardList, color: 'text-orange-600', bg: 'bg-orange-50', path: '/tickets' },
  ];

  return (
    <div className="space-y-8">
      {/* Stat Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {stats.map((stat) => (
          <Link 
            key={stat.label} 
            to={stat.path}
            className="bg-white rounded-xl shadow-sm p-6 border border-gray-100 flex items-center hover:shadow-md hover:border-gray-200 transition-all cursor-pointer"
          >
            <div className={`${stat.bg} p-3 rounded-lg mr-4`}>
              <stat.icon className={`w-6 h-6 ${stat.color}`} />
            </div>
            <div>
              <div className="text-gray-500 text-sm font-medium">{stat.label}</div>
              <div className="text-2xl font-bold text-gray-900">{stat.value}</div>
            </div>
          </Link>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Sales Pipeline Chart */}
        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <h3 className="text-lg font-bold text-gray-800 mb-6">Sales Pipeline (Deals by Stage)</h3>
          <div className="h-80">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={data?.deals_by_stage}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#f0f0f0" />
                <XAxis dataKey="name" axisLine={false} tickLine={false} tick={{fill: '#9ca3af', fontSize: 12}} />
                <YAxis allowDecimals={false} axisLine={false} tickLine={false} tick={{fill: '#9ca3af', fontSize: 12}} />
                <Tooltip 
                  contentStyle={{ borderRadius: '8px', border: 'none', boxShadow: '0 4px 6px -1px rgb(0 0 0 / 0.1)' }}
                />
                <Bar dataKey="value" fill="#0f172a" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Tasks Section */}
        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100 overflow-hidden">
          <div className="flex justify-between items-center mb-6">
            <h3 className="text-lg font-bold text-gray-800">Recent Tasks</h3>
            <button 
              onClick={() => setIsTaskModalOpen(true)}
              className="text-xs bg-slate-100 hover:bg-slate-200 text-slate-700 px-2 py-1 rounded font-bold flex items-center"
            >
              <Plus className="w-3 h-3 mr-1" /> Add Task
            </button>
          </div>
          <div className="space-y-4">
            {tasks.map((task) => (
              <div key={task.id} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div className="flex items-center overflow-hidden">
                  <CheckCircle className={`w-5 h-5 mr-3 flex-shrink-0 ${task.is_completed ? 'text-green-500' : 'text-gray-300'}`} />
                  <div className="truncate">
                    <div className={`text-sm font-medium truncate ${task.is_completed ? 'line-through text-gray-400' : 'text-gray-900'}`}>{task.title}</div>
                    <div className="text-xs text-gray-400">{task.due_date || 'No due date'}</div>
                  </div>
                </div>
              </div>
            ))}
            {tasks.length === 0 && <p className="text-center py-10 text-gray-400 text-sm italic">No pending tasks.</p>}
          </div>
        </div>

        {/* Support Tickets Section */}
        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100 overflow-hidden">
          <div className="flex justify-between items-center mb-6">
            <h3 className="text-lg font-bold text-gray-800">Support Overview</h3>
            <Link to="/tickets" className="text-xs text-blue-600 hover:underline font-bold">View All</Link>
          </div>
          <div className="space-y-4">
            {tickets.map((ticket) => (
              <div key={ticket.id} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div className="flex items-center overflow-hidden">
                  <LifeBuoy className="w-5 h-5 mr-3 text-orange-400 flex-shrink-0" />
                  <div className="truncate">
                    <div className="text-sm font-medium text-gray-900 truncate">{ticket.subject}</div>
                    <div className="flex gap-2">
                      <span className="text-[10px] uppercase font-bold text-gray-400">{ticket.status}</span>
                      <span className="text-[10px] uppercase font-bold text-orange-500">{ticket.priority}</span>
                    </div>
                  </div>
                </div>
              </div>
            ))}
            {tickets.length === 0 && <p className="text-center py-10 text-gray-400 text-sm italic">No active tickets.</p>}
          </div>
        </div>

        {/* Support Tickets Chart */}
        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
          <h3 className="text-lg font-bold text-gray-800 mb-6">Customer Support Status</h3>
          <div className="h-80 flex flex-col items-center">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={data?.tickets_by_status}
                  cx="50%"
                  cy="50%"
                  innerRadius={60}
                  outerRadius={100}
                  paddingAngle={5}
                  dataKey="value"
                >
                  {data?.tickets_by_status.map((_, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
            <div className="flex gap-4 mt-2">
              {data?.tickets_by_status.map((_, index) => {
                const item = data?.tickets_by_status[index];
                if (!item) return null;
                return (
                  <div key={item.name} className="flex items-center text-xs text-gray-600">
                    <div className="w-3 h-3 rounded-full mr-1" style={{ backgroundColor: COLORS[index % COLORS.length] }}></div>
                    {item.name}
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      </div>
      <TaskModal 
        isOpen={isTaskModalOpen} 
        onClose={() => setIsTaskModalOpen(false)} 
        onSuccess={fetchDashboard} 
      />
    </div>
  );
};

export default Dashboard;
