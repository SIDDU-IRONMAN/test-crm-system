import React, { useEffect, useState } from 'react';
import apiClient from '../api/client';
import { LifeBuoy, AlertCircle, Clock, CheckCircle, Plus } from 'lucide-react';
import TicketModal from '../components/TicketModal';

interface Ticket {
  id: string;
  subject: string;
  description: string;
  status: string;
  priority: string;
  contact_id: string;
}

const Tickets: React.FC = () => {
  const [tickets, setTickets] = useState<Ticket[]>([]);
  const [loading, setLoading] = useState(true);
  const [isModalOpen, setIsModalOpen] = useState(false);

  const fetchTickets = async () => {
    try {
      const response = await apiClient.get('/tickets/');
      setTickets(response.data);
    } catch (err) {
      console.error('Failed to load tickets', err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchTickets();
  }, []);

  const getPriorityColor = (priority: string) => {
    switch (priority) {
      case 'High': return 'text-red-600 bg-red-50';
      case 'Medium': return 'text-orange-600 bg-orange-50';
      default: return 'text-blue-600 bg-blue-50';
    }
  };

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'Resolved': return <CheckCircle className="w-4 h-4 text-green-500 mr-2" />;
      case 'In Progress': return <Clock className="w-4 h-4 text-blue-500 mr-2" />;
      default: return <AlertCircle className="w-4 h-4 text-gray-400 mr-2" />;
    }
  };

  if (loading) return <div className="text-center py-10">Loading tickets...</div>;

  return (
    <div>
      <div className="flex justify-between items-center mb-6">
        <h2 className="text-2xl font-bold text-gray-800">Support Tickets</h2>
        <button 
          onClick={() => setIsModalOpen(true)}
          className="bg-slate-900 text-white px-4 py-2 rounded-lg flex items-center hover:bg-slate-800 transition-colors"
        >
          <Plus className="w-4 h-4 mr-2" />
          New Ticket
        </button>
      </div>

      <div className="grid grid-cols-1 gap-4">
        {tickets.map((ticket) => (
          <div key={ticket.id} className="bg-white p-6 rounded-xl shadow-sm border border-gray-100 hover:border-gray-200 transition-all">
            <div className="flex justify-between items-start mb-4">
              <div className="flex items-center">
                {getStatusIcon(ticket.status)}
                <h3 className="font-bold text-gray-900">{ticket.subject}</h3>
              </div>
              <span className={`text-xs px-2 py-1 rounded-full font-bold ${getPriorityColor(ticket.priority)}`}>
                {ticket.priority}
              </span>
            </div>
            <p className="text-gray-600 text-sm mb-4">{ticket.description}</p>
            <div className="flex justify-between items-center pt-4 border-t border-gray-50">
              <div className="text-xs text-gray-400 font-medium">Status: {ticket.status}</div>
              <button className="text-xs font-bold text-slate-900 hover:underline">View Conversation</button>
            </div>
          </div>
        ))}

        {tickets.length === 0 && (
          <div className="bg-gray-50 border-2 border-dashed border-gray-200 rounded-xl py-12 flex flex-col items-center">
            <LifeBuoy className="w-12 h-12 text-gray-300 mb-4" />
            <p className="text-gray-500">No support tickets yet.</p>
          </div>
        )}
      </div>

      <TicketModal 
        isOpen={isModalOpen} 
        onClose={() => setIsModalOpen(false)} 
        onSuccess={fetchTickets} 
      />
    </div>
  );
};

export default Tickets;
