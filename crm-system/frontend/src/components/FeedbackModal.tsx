import React, { useState } from 'react';
import { X, Star } from 'lucide-react';
import apiClient from '../api/client';

interface FeedbackModalProps {
  isOpen: boolean;
  onClose: () => void;
  contactId: string;
  contactName: string;
}

const FeedbackModal: React.FC<FeedbackModalProps> = ({ isOpen, onClose, contactId, contactName }) => {
  const [rating, setRating] = useState(5);
  const [comment, setComment] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  if (!isOpen) return null;

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    try {
      await apiClient.post('/feedbacks/', {
        rating,
        comment,
        contact_id: contactId
      });
      onClose();
    } catch (err) {
      setError('Failed to save feedback');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4">
      <div className="bg-white rounded-xl shadow-xl max-w-md w-full overflow-hidden">
        <div className="flex justify-between items-center p-6 border-b">
          <h3 className="text-xl font-bold text-gray-800">Feedback for {contactName}</h3>
          <button onClick={onClose} className="text-gray-400 hover:text-gray-600">
            <X className="w-6 h-6" />
          </button>
        </div>

        <form onSubmit={handleSubmit} className="p-6">
          {error && <div className="text-red-500 mb-4">{error}</div>}
          <div className="flex justify-center gap-2 mb-6">
            {[1, 2, 3, 4, 5].map((s) => (
              <button
                key={s}
                type="button"
                onClick={() => setRating(s)}
                className={`transition-colors ${rating >= s ? 'text-yellow-400' : 'text-gray-200'}`}
              >
                <Star className="w-8 h-8 fill-current" />
              </button>
            ))}
          </div>

          <textarea
            className="w-full border rounded-lg p-3 h-32 focus:ring-2 focus:ring-slate-500 outline-none mb-6"
            placeholder="What does the customer think about our service?"
            value={comment}
            onChange={(e) => setComment(e.target.value)}
          />

          <div className="flex gap-3 justify-end">
            <button type="button" onClick={onClose} className="px-4 py-2 text-gray-600">Cancel</button>
            <button type="submit" disabled={loading} className="bg-slate-900 text-white px-6 py-2 rounded-lg font-bold">
              {loading ? 'Saving...' : 'Save Feedback'}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};

export default FeedbackModal;
