import React, { useState } from 'react';
import { X } from 'lucide-react';
import apiClient from '../api/client';

interface Lead {
  id: string;
  first_name: string;
  last_name: string;
  company_name?: string;
}

interface LeadConvertModalProps {
  isOpen: boolean;
  onClose: () => void;
  onSuccess: () => void;
  lead: Lead | null;
}

const LeadConvertModal: React.FC<LeadConvertModalProps> = ({ isOpen, onClose, onSuccess, lead }) => {
  const [createDeal, setCreateDeal] = useState(true);
  const [dealAmount, setDealAmount] = useState('0.00');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  if (!isOpen || !lead) return null;

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      await apiClient.post(`/leads/${lead.id}/convert`, {
        create_deal: createDeal,
        deal_amount: createDeal ? parseFloat(dealAmount) || 0 : 0,
      });
      onSuccess();
      onClose();
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to convert lead');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4">
      <div className="bg-white rounded-xl shadow-xl max-w-md w-full overflow-hidden">
        <div className="flex justify-between items-center p-6 border-b">
          <h3 className="text-xl font-bold text-gray-800">Convert Lead to Customer</h3>
          <button onClick={onClose} className="text-gray-400 hover:text-gray-600 transition-colors">
            <X className="w-6 h-6" />
          </button>
        </div>

        <form onSubmit={handleSubmit} className="p-6">
          {error && <div className="bg-red-50 text-red-600 p-3 rounded-lg text-sm mb-4 border border-red-100">{error}</div>}

          <div className="mb-6">
            <p className="text-gray-600 text-sm leading-relaxed">
              Converting <span className="font-bold text-gray-800">{lead.first_name} {lead.last_name}</span> will:
            </p>
            <ul className="list-disc pl-5 mt-2 space-y-1 text-sm text-gray-600">
              <li>Create a new Contact record.</li>
              {lead.company_name && (
                <li>Create a new Company named <span className="font-semibold text-gray-800">"{lead.company_name}"</span> if it does not exist.</li>
              )}
              <li>Mark the Lead status as <span className="font-semibold text-green-600">"Qualified"</span>.</li>
            </ul>
          </div>

          <div className="mb-4 flex items-center">
            <input
              type="checkbox"
              id="createDeal"
              checked={createDeal}
              onChange={(e) => setCreateDeal(e.target.checked)}
              className="h-4 w-4 text-slate-900 border-gray-300 rounded focus:ring-slate-500"
            />
            <label htmlFor="createDeal" className="ml-2 block text-sm font-semibold text-gray-700">
              Create an associated Deal / Opportunity
            </label>
          </div>

          {createDeal && (
            <div className="mb-6">
              <label className="block text-sm font-semibold text-gray-700 mb-1">Deal Value (Revenue)</label>
              <div className="relative rounded-lg shadow-sm">
                <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                  <span className="text-gray-500 sm:text-sm">$</span>
                </div>
                <input
                  type="number"
                  step="0.01"
                  value={dealAmount}
                  onChange={(e) => setDealAmount(e.target.value)}
                  className="w-full pl-7 pr-3 py-2 border rounded-lg focus:ring-2 focus:ring-slate-500 outline-none transition-all"
                  placeholder="0.00"
                  required={createDeal}
                />
              </div>
            </div>
          )}

          <div className="flex gap-3 justify-end">
            <button
              type="button"
              onClick={onClose}
              className="px-4 py-2 text-gray-600 font-medium hover:bg-gray-100 rounded-lg transition-colors"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={loading}
              className="px-6 py-2 bg-indigo-600 text-white font-bold rounded-lg hover:bg-indigo-700 disabled:opacity-50 transition-colors"
            >
              {loading ? 'Converting...' : 'Convert Lead'}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};

export default LeadConvertModal;
