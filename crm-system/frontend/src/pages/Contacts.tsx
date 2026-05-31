import React, { useEffect, useState } from 'react';
import apiClient from '../api/client';
import { UserPlus, Mail, Phone, Building, Star } from 'lucide-react';
import ContactModal from '../components/ContactModal';
import FeedbackModal from '../components/FeedbackModal';
import { useAuth } from '../context/AuthContext';

interface Contact {
  id: string;
  first_name: string;
  last_name: string;
  email: string;
  phone: string;
  company_id?: string;
  company?: {
    name: string;
  };
}

const Contacts: React.FC = () => {
  const { user } = useAuth();
  const [contacts, setContacts] = useState<Contact[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [isFeedbackOpen, setIsFeedbackOpen] = useState(false);
  const [selectedContact, setSelectedContact] = useState<{id: string, name: string} | null>(null);

  const fetchContacts = async () => {
    try {
      const response = await apiClient.get('/contacts/');
      setContacts(response.data);
    } catch (err) {
      setError('Failed to load contacts');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleDeleteContact = async (id: string) => {
    if (window.confirm('Are you sure you want to delete this contact?')) {
      try {
        await apiClient.delete(`/contacts/${id}`);
        fetchContacts();
      } catch (err) {
        console.error('Failed to delete contact', err);
        alert('You do not have permission to delete contacts.');
      }
    }
  };

  useEffect(() => {
    fetchContacts();
  }, []);

  if (loading) return <div className="text-center py-10">Loading contacts...</div>;

  return (
    <div>
      <div className="flex justify-between items-center mb-6">
        <h2 className="text-2xl font-bold text-gray-800">Contacts</h2>
        <button 
          onClick={() => setIsModalOpen(true)}
          className="bg-slate-900 text-white px-4 py-2 rounded-lg flex items-center hover:bg-slate-800 transition-colors"
        >
          <UserPlus className="w-4 h-4 mr-2" />
          Add Contact
        </button>
      </div>

      {error && <div className="bg-red-100 text-red-700 p-4 rounded-lg mb-6">{error}</div>}

      <div className="bg-white rounded-lg shadow-sm overflow-hidden">
        <table className="min-w-full divide-y divide-gray-200">
          <thead className="bg-gray-50">
            <tr>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Name</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Contact Info</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Company</th>
              <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Actions</th>
            </tr>
          </thead>
          <tbody className="bg-white divide-y divide-gray-200">
            {contacts.length === 0 ? (
              <tr>
                <td colSpan={4} className="px-6 py-10 text-center text-gray-500">
                  No contacts found. Start by adding one!
                </td>
              </tr>
            ) : (
              contacts.map((contact) => (
                <tr key={contact.id} className="hover:bg-gray-50 transition-colors">
                  <td className="px-6 py-4 whitespace-nowrap">
                    <div className="font-medium text-gray-900">{contact.first_name} {contact.last_name}</div>
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <div className="flex flex-col text-sm text-gray-600">
                      <div className="flex items-center mb-1">
                        <Mail className="w-3 h-3 mr-2" /> {contact.email}
                      </div>
                      <div className="flex items-center">
                        <Phone className="w-3 h-3 mr-2" /> {contact.phone || 'N/A'}
                      </div>
                    </div>
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap">
                    <div className="flex items-center text-sm text-gray-600">
                      <Building className="w-4 h-4 mr-2" />
                      {contact.company ? contact.company.name : 'None'}
                    </div>
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm font-medium">
                    <button 
                      onClick={() => {
                        setSelectedContact({id: contact.id, name: `${contact.first_name} ${contact.last_name}`});
                        setIsFeedbackOpen(true);
                      }}
                      className="text-yellow-500 hover:text-yellow-600 mr-4"
                      title="Customer Feedback"
                    >
                      <Star className="w-4 h-4 fill-current" />
                    </button>
                    {user?.role === 'admin' && (
                      <>
                        <button className="text-slate-600 hover:text-slate-900 mr-4">Edit</button>
                        <button 
                          onClick={() => handleDeleteContact(contact.id)}
                          className="text-red-600 hover:text-red-900"
                        >
                          Delete
                        </button>
                      </>
                    )}
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>

      <ContactModal 
        isOpen={isModalOpen} 
        onClose={() => setIsModalOpen(false)} 
        onSuccess={fetchContacts} 
      />

      {selectedContact && (
        <FeedbackModal
          isOpen={isFeedbackOpen}
          onClose={() => setIsFeedbackOpen(false)}
          contactId={selectedContact.id}
          contactName={selectedContact.name}
        />
      )}
    </div>
  );
};

export default Contacts;
