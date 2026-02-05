import React, { useState } from 'react'
import { certificateAPI } from '../api/endpoints'

export default function VerifyCertificate() {
  const [verificationMethod, setVerificationMethod] = useState('certificate_number')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  const [formData, setFormData] = useState({
    certificateNumber: '',
    certificateHash: '',
  })

  const handleInputChange = (e) => {
    const { name, value } = e.target
    setFormData(prev => ({ ...prev, [name]: value }))
  }

  const handleVerifyByCertificateNumber = async (e) => {
    e.preventDefault()
    try {
      setLoading(true)
      setError(null)
      setResult(null)

      const response = await certificateAPI.verifyByCertificateNumber({
        certificate_number: formData.certificateNumber
      })

      setResult(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || 'Verification failed')
    } finally {
      setLoading(false)
    }
  }

  const handleVerifyByHash = async (e) => {
    e.preventDefault()
    try {
      setLoading(true)
      setError(null)
      setResult(null)

      const response = await certificateAPI.verifyByHash({
        certificate_hash: formData.certificateHash
      })

      setResult(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || 'Verification failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div>
      <h1 className="text-3xl font-bold mb-8">Verify Certificate</h1>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Verification Form */}
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-xl font-bold mb-6">Verification Methods</h2>

          {/* Method Selector */}
          <div className="mb-6 space-y-3">
            <label className="flex items-center cursor-pointer">
              <input
                type="radio"
                name="method"
                value="certificate_number"
                checked={verificationMethod === 'certificate_number'}
                onChange={(e) => setVerificationMethod(e.target.value)}
                className="mr-3"
              />
              <span>Verify by Certificate Number</span>
            </label>
            <label className="flex items-center cursor-pointer">
              <input
                type="radio"
                name="method"
                value="hash"
                checked={verificationMethod === 'hash'}
                onChange={(e) => setVerificationMethod(e.target.value)}
                className="mr-3"
              />
              <span>Verify by Certificate Hash</span>
            </label>
          </div>

          {/* Forms */}
          {verificationMethod === 'certificate_number' && (
            <form onSubmit={handleVerifyByCertificateNumber}>
              <div className="mb-4">
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Certificate Number
                </label>
                <input
                  type="text"
                  name="certificateNumber"
                  value={formData.certificateNumber}
                  onChange={handleInputChange}
                  placeholder="e.g., CERT-01-2024"
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg"
                  required
                />
              </div>
              <button
                type="submit"
                disabled={loading}
                className="w-full bg-blue-600 text-white font-bold py-2 px-4 rounded-lg hover:bg-blue-700 disabled:opacity-50"
              >
                {loading ? 'Verifying...' : 'Verify Certificate'}
              </button>
            </form>
          )}

          {verificationMethod === 'hash' && (
            <form onSubmit={handleVerifyByHash}>
              <div className="mb-4">
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Certificate Hash (SHA-256)
                </label>
                <textarea
                  name="certificateHash"
                  value={formData.certificateHash}
                  onChange={handleInputChange}
                  placeholder="Paste the SHA-256 hash here"
                  rows="4"
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg font-mono text-sm"
                  required
                />
              </div>
              <button
                type="submit"
                disabled={loading}
                className="w-full bg-blue-600 text-white font-bold py-2 px-4 rounded-lg hover:bg-blue-700 disabled:opacity-50"
              >
                {loading ? 'Verifying...' : 'Verify Certificate'}
              </button>
            </form>
          )}
        </div>

        {/* Result Display */}
        <div className="bg-white rounded-lg shadow p-6">
          <h2 className="text-xl font-bold mb-6">Verification Result</h2>

          {error && (
            <div className="bg-red-50 border-l-4 border-red-600 p-4 mb-4">
              <p className="text-red-700 font-bold">❌ Verification Failed</p>
              <p className="text-red-600 text-sm mt-2">{error}</p>
            </div>
          )}

          {result && (
            <div>
              <div className={`border-l-4 p-4 mb-6 ${result.is_valid ? 'bg-green-50 border-green-600' : 'bg-red-50 border-red-600'}`}>
                <p className={`font-bold text-lg ${result.is_valid ? 'text-green-700' : 'text-red-700'}`}>
                  {result.is_valid ? '✅ Valid Certificate' : '❌ Invalid Certificate'}
                </p>
                <p className={`text-sm mt-1 ${result.is_valid ? 'text-green-600' : 'text-red-600'}`}>
                  This certificate has been verified and is {result.is_valid ? 'authentic' : 'not authentic'}
                </p>
              </div>

              <div className="bg-gray-50 rounded p-4 space-y-3">
                <div>
                  <p className="text-gray-600 text-sm">Certificate Number</p>
                  <p className="font-mono font-bold">{result.certificate?.certificate_number}</p>
                </div>
                <div>
                  <p className="text-gray-600 text-sm">Title</p>
                  <p className="font-bold">{result.certificate?.title}</p>
                </div>
                <div>
                  <p className="text-gray-600 text-sm">Issue Date</p>
                  <p>{result.certificate?.issue_date}</p>
                </div>
                {result.certificate?.expiry_date && (
                  <div>
                    <p className="text-gray-600 text-sm">Expiry Date</p>
                    <p>{result.certificate?.expiry_date}</p>
                  </div>
                )}
                <div>
                  <p className="text-gray-600 text-sm">Verification Count</p>
                  <p className="font-bold">{result.certificate?.verification_count}</p>
                </div>
                <div>
                  <p className="text-gray-600 text-sm">Verified At</p>
                  <p className="text-xs font-mono">{new Date(result.verified_at).toLocaleString()}</p>
                </div>
              </div>

              <div className="mt-4 p-3 bg-blue-50 rounded text-sm text-blue-600">
                <p className="font-bold mb-1">🔒 Security Information</p>
                <p>This certificate was verified using: <strong>{result.verification_method}</strong></p>
              </div>
            </div>
          )}

          {!error && !result && (
            <div className="text-center text-gray-500 py-8">
              <p>🔍 Enter certificate details to verify</p>
              <p className="text-sm mt-2">All verifications are logged and timestamped</p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
