import React from 'react';
import { Link, Outlet, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { Users, Building2, Briefcase, ClipboardList, LogOut, LayoutDashboard, LifeBuoy, Compass } from 'lucide-react';

const MainLayout: React.FC = () => {
  const { logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  const navItems = [
    { name: 'Dashboard', icon: LayoutDashboard, path: '/' },
    { name: 'Leads', icon: Compass, path: '/leads' },
    { name: 'Contacts', icon: Users, path: '/contacts' },
    { name: 'Companies', icon: Building2, path: '/companies' },
    { name: 'Deals', icon: Briefcase, path: '/deals' },
    { name: 'Support', icon: LifeBuoy, path: '/tickets' },
    { name: 'Activities', icon: ClipboardList, path: '/activities' },
  ];

  return (
    <div className="flex h-screen bg-gray-100">
      {/* Sidebar */}
      <div className="w-64 bg-slate-900 text-white flex flex-col">
        <div className="p-6 text-2xl font-bold border-b border-slate-800">
          Nexus CRM
        </div>
        <nav className="flex-grow py-4">
          {navItems.map((item) => (
            <Link
              key={item.name}
              to={item.path}
              className="flex items-center px-6 py-3 hover:bg-slate-800 transition-colors"
            >
              <item.icon className="w-5 h-5 mr-3" />
              {item.name}
            </Link>
          ))}
        </nav>
        <button
          onClick={handleLogout}
          className="flex items-center px-6 py-4 border-t border-slate-800 hover:bg-slate-800 transition-colors text-red-400"
        >
          <LogOut className="w-5 h-5 mr-3" />
          Logout
        </button>
      </div>

      {/* Main Content */}
      <div className="flex-grow flex flex-col overflow-hidden">
        <header className="bg-white shadow-sm h-16 flex items-center px-8">
          <h1 className="text-xl font-semibold text-gray-800">Nexus Dashboard</h1>
        </header>
        <main className="flex-grow overflow-y-auto p-8">
          <Outlet />
        </main>
      </div>
    </div>
  );
};

export default MainLayout;
