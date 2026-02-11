'use client';

import { useState } from 'react';

export default function ReferralPage() {
  const [formData, setFormData] = useState({
    to: '',
    firstName: '',
    referrerName: '',
    courseName: 'Full Stack Web Development',
    currency: 'USD',
    amount: '100',
    environment: 'staging'
  });

  const [isLoading, setIsLoading] = useState(false);
  const [result, setResult] = useState<any>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsLoading(true);
    setResult(null);

    try {
      const response = await fetch('/api/trigger-workflow', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(formData),
      });

      const data = await response.json();
      setResult(data);
    } catch (error) {
      setResult({ status: 'error', message: 'Network error or workflow unavailable' });
    } finally {
      setIsLoading(false);
    }
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  return (
    <div className="container">
      <div className="glass-card">
        <h1>Medbuddy Referral</h1>
        <p className="subtitle">Send follow-up email via automation workflow</p>

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label>Recipient Email</label>
            <input
              type="email"
              name="to"
              placeholder="user@example.com"
              required
              value={formData.to}
              onChange={handleChange}
            />
          </div>

          <div className="form-group" style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '15px' }}>
            <div>
              <label>First Name</label>
              <input
                type="text"
                name="firstName"
                placeholder="John"
                required
                value={formData.firstName}
                onChange={handleChange}
              />
            </div>
            <div>
              <label>Environment</label>
              <select name="environment" value={formData.environment} onChange={handleChange}>
                <option value="staging">Staging</option>
                <option value="production">Production</option>
              </select>
            </div>
          </div>

          <div className="form-group">
            <label>Referrer Name</label>
            <input
              type="text"
              name="referrerName"
              placeholder="Jane Doe"
              required
              value={formData.referrerName}
              onChange={handleChange}
            />
          </div>

          <div className="form-group">
            <label>Course Name</label>
            <input
              type="text"
              name="courseName"
              value={formData.courseName}
              onChange={handleChange}
            />
          </div>

          <div className="form-group" style={{ display: 'grid', gridTemplateColumns: '1fr 2fr', gap: '15px' }}>
            <div>
              <label>Currency</label>
              <select name="currency" value={formData.currency} onChange={handleChange}>
                <option value="USD">USD</option>
                <option value="NGN">NGN</option>
                <option value="KES">KES</option>
              </select>
            </div>
            <div>
              <label>Amount</label>
              <input
                type="number"
                name="amount"
                value={formData.amount}
                onChange={handleChange}
              />
            </div>
          </div>

          <button type="submit" disabled={isLoading}>
            {isLoading ? <div className="loading-spinner"></div> : 'Trigger Workflow'}
          </button>
        </form>

        {result && (
          <div className={`success-message ${result.status === 'error' ? 'error' : ''}`}>
            {result.status === 'success' ? (
              <>
                <strong>Success!</strong><br />
                Workflow ID: {result.id}
              </>
            ) : (
              result.message
            )}
          </div>
        )}
      </div>
    </div>
  );
}
