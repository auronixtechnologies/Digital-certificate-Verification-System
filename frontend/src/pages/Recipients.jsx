import React, { useEffect, useState } from 'react'
import { recipientAPI, certificateAPI } from '../api/endpoints'

export default function Recipients() {
  const [recipients, setRecipients] = useState([])
  const [certificates, setCertificates] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const [showForm, setShowForm] = useState(false)
  const [filterCertId, setFilterCertId] = useState('')
  const [formData, setFormData] = useState({
    first_name: '',
    last_name: '',
    email: '',
    certificate_id: '',
    registration_number: '',
    roll_number: '',
    department: '',
    batch_year: new Date().getFullYear(),
    date_of_birth: '',
    phone_number: '',
  })

  useEffect(() => {
    fetchData()
  }, [])

  const fetchData = async () => {
    try {
      setLoading(true)
      const [recRes, certRes] = await Promise.all([
        recipientAPI.getAll(),
        certificateAPI.getAll(),
      ])
      setRecipients(recRes.data)
      setCertificates(certRes.data)
    } catch (err) {
      setError('Failed to fetch data')
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const handleInputChange = (e) => {
    const { name, value } = e.target
    setFormData(prev => ({ ...prev, [name]: value }))
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    try {
      await recipientAPI.create({
        ...formData,
        certificate_id: parseInt(formData.certificate_id),
        batch_year: parseInt(formData.batch_year),
      })
      setFormData({
        first_name: '',
        last_name: '',
        email: '',
        certificate_id: '',
        registration_number: '',
        roll_number: '',
        department: '',
        batch_year: new Date().getFullYear(),
        date_of_birth: '',
        phone_number: '',
      })
      setShowForm(false)
      fetchData()
    } catch (err) {
      setError('Failed to create recipient: ' + (err.response?.data?.detail || err.message))
    }
  }

  const handleDelete = async (id) => {
    if (confirm('Are you sure you want to delete this recipient?')) {
      try {
        await recipientAPI.delete(id)
        fetchData()
      } catch (err) {
        setError('Failed to delete recipient')
      }
    }
  }

  const handleResendToken = async (id) => {
    try {
      await recipientAPI.resendToken(id)
      alert('Verification token sent to email')
      fetchData()
    } catch (err) {
      setError('Failed to resend token: ' + (err.response?.data?.detail || err.message))
    }
  }

  const getCertificateNumber = (id) => {
    return certificates.find(c => c.id === id)?.certificate_number || 'Unknown'
  }

  const getCertificateTitle = (id) => {
    return certificates.find(c => c.id === id)?.title || 'Unknown'
  }

  const filteredRecipients = filterCertId
    ? recipients.filter(r => r.certificate_id === parseInt(filterCertId))
    : recipients

  return (
    <div>
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-2xl font-bold">Recipients</h1>
        <button
          onClick={() => setShowForm(!showForm)}
          className="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
        >
          {showForm ? 'Cancel' : '+ Add Recipient'}
        </button>
      </div>

      {error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
          {error}
        </div>
      )}

      {showForm && (
        <form onSubmit={handleSubmit} className="bg-white rounded-lg shadow p-6 mb-6">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700">First Name</label>
              <input
                type="text"
                name="first_name"
                value={formData.first_name}
                onChange={handleInputChange}
                required
                className="mt-1 w-full px-3 py-2 border border-gray-300 rounded-md"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700">Last Name</label>
              <input
                type="text"
                name="last_name"
                value={formData.last_name}
                onChange={handleInputChange}
                required
                className="mt-1 w-full px-3 py-2 border border-gray-300 rounded-md"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700">Email</label>
              <input
                type="email"
                name="email"
                value={formData.email}
                onChange={handleInputChange}
                required
                className="mt-1 w-full px-3 py-2 border border-gray-300 rounded-md"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700">Certificate</label>
              <select
                name="certificate_id"
                value={formData.certificate_id}
                onChange={handleInputChange}
                required
                className="mt-1 w-full px-3 py-2 border border-gray-300 rounded-md"
              >
                <option value="">Select Certificate</option>
                {certificates.map(cert => (
                  <option key={cert.id} value={cert.id}>
                    {cert.certificate_number} - {cert.title}
                  </option>
                ))}
              </select>
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700">Registration Number</label>
              <input
                type="text"
                name="registration_number"
                value={formData.registration_number}
                onChange={handleInputChange}
                className="mt-1 w-full px-3 py-2 border border-gray-300 rounded-md"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700">Roll Number</label>
              <input
                type="text"
                name="roll_number"
                value={formData.roll_number}
                onChange={handleInputChange}
                className="mt-1 w-full px-3 py-2 border border-gray-300 rounded-md"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700">Department</label>
              <input
                type="text"
                name="department"
                value={formData.department}
                onChange={handleInputChange}
                className="mt-1 w-full px-3 py-2 border border-gray-300 rounded-md"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700">Batch Year</label>
              <input
                type="number"
                name="batch_year"
                value={formData.batch_year}
                onChange={handleInputChange}
                className="mt-1 w-full px-3 py-2 border border-gray-300 rounded-md"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700">Date of Birth</label>
              <input
                type="date"
                name="date_of_birth"
                value={formData.date_of_birth}
                onChange={handleInputChange}
                className="mt-1 w-full px-3 py-2 border border-gray-300 rounded-md"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700">Phone Number</label>
              <input
                type="tel"
                name="phone_number"
                value={formData.phone_number}
                onChange={handleInputChange}
                className="mt-1 w-full px-3 py-2 border border-gray-300 rounded-md"
              />
            </div>
          </div>
          <button
            type="submit"
            className="mt-4 bg-green-600 text-white px-4 py-2 rounded hover:bg-green-700"
          >
            Add Recipient
          </button>
        </form>
      )}

      <div className="mb-4">
        <label className="block text-sm font-medium text-gray-700 mb-2">Filter by Certificate</label>
        <select
          value={filterCertId}
          onChange={(e) => setFilterCertId(e.target.value)}
          className="px-3 py-2 border border-gray-300 rounded-md"
        >
          <option value="">All Recipients</option>
          {certificates.map(cert => (
            <option key={cert.id} value={cert.id}>
              {cert.certificate_number} - {cert.title}
            </option>
          ))}
        </select>
      </div>

      {loading ? (
        <p className="text-center text-gray-500">Loading...</p>
      ) : (
        <div className="overflow-x-auto bg-white rounded-lg shadow">
          {filteredRecipients.length === 0 ? (
            <div className="p-4 text-center text-gray-500">No recipients found</div>
          ) : (
            <table className="w-full">
              <thead className="bg-gray-100 border-b">
                <tr>
                  <th className="px-4 py-3 text-left font-semibold">Name</th>
                  <th className="px-4 py-3 text-left font-semibold">Email</th>
                  <th className="px-4 py-3 text-left font-semibold">Certificate</th>
                  <th className="px-4 py-3 text-left font-semibold">Department</th>
                  <th className="px-4 py-3 text-left font-semibold">Batch</th>
                  <th className="px-4 py-3 text-left font-semibold">Status</th>
                  <th className="px-4 py-3 text-left font-semibold">Actions</th>
                </tr>
              </thead>
              <tbody>
                {filteredRecipients.map(recipient => (
                  <tr key={recipient.id} className="border-b hover:bg-gray-50">
                    <td className="px-4 py-3 font-medium">{recipient.first_name} {recipient.last_name}</td>
                    <td className="px-4 py-3 text-sm">{recipient.email}</td>
                    <td className="px-4 py-3 text-sm">{getCertificateNumber(recipient.certificate_id)}</td>
                    <td className="px-4 py-3 text-sm">{recipient.department || '-'}</td>
                    <td className="px-4 py-3">{recipient.batch_year}</td>
                    <td className="px-4 py-3">
                      <span className={`px-2 py-1 rounded text-white text-xs font-semibold ${recipient.is_verified ? 'bg-green-600' : 'bg-yellow-600'}`}>
                        {recipient.is_verified ? 'Verified' : 'Pending'}
                      </span>
                    </td>
                    <td className="px-4 py-3 text-sm space-x-2">
                      {!recipient.is_verified && (
                        <button
                          onClick={() => handleResendToken(recipient.id)}
                          className="text-blue-600 hover:text-blue-800 font-medium"
                        >
                          Resend
                        </button>
                      )}
                      <button
                        onClick={() => handleDelete(recipient.id)}
                        className="text-red-600 hover:text-red-800 font-medium"
                      >
                        Delete
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </div>
      )}
    </div>
  )
}
