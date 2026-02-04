// ==================== WP3 API INTEGRATION ====================
// Kết nối với backend WP3 (FastAPI)

const WP3_BASE_URL = 'http://127.0.0.1:8000/api';

// ==================== WEATHER API ====================
const WeatherAPI = {
    async getCurrent(lat, lon) {
        try {
            const response = await fetch(`${WP3_BASE_URL}/weather/current?lat=${lat}&lon=${lon}`);
            if (!response.ok) throw new Error('Weather API failed');
            return await response.json();
        } catch (error) {
            console.error('Error fetching weather:', error);
            return {
                location: 'Hà Nội',
                temperature: 25,
                humidity: 70,
                precipitation: 0,
                description: 'Không có dữ liệu'
            };
        }
    },

    async getForecast(lat, lon, days = 7) {
        try {
            const response = await fetch(`${WP3_BASE_URL}/weather/forecast?lat=${lat}&lon=${lon}&days=${days}`);
            if (!response.ok) throw new Error('Forecast API failed');
            return await response.json();
        } catch (error) {
            console.error('Error fetching forecast:', error);
            return [];
        }
    }
};

// ==================== CROPS API ====================
const CropsAPI = {
    async getAll() {
        try {
            const response = await fetch(`${WP3_BASE_URL}/crops/`);
            if (!response.ok) throw new Error('Crops API failed');
            return await response.json();
        } catch (error) {
            console.error('Error fetching crops:', error);
            return [];
        }
    },

    async getById(cropId) {
        try {
            const response = await fetch(`${WP3_BASE_URL}/crops/${cropId}`);
            if (!response.ok) throw new Error('Crop API failed');
            return await response.json();
        } catch (error) {
            console.error('Error fetching crop:', error);
            return null;
        }
    },

    async create(cropData) {
        try {
            const response = await fetch(`${WP3_BASE_URL}/crops/`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(cropData)
            });
            if (!response.ok) throw new Error('Create crop failed');
            return await response.json();
        } catch (error) {
            console.error('Error creating crop:', error);
            return null;
        }
    }
};

// ==================== PESTS API ====================
const PestsAPI = {
    async identifyFromImage(imageFile, location = null) {
        try {
            const formData = new FormData();
            formData.append('image', imageFile);
            if (location) {
                formData.append('location', location);
            }

            const response = await fetch(`${WP3_BASE_URL}/pests/identify`, {
                method: 'POST',
                body: formData
            });

            if (!response.ok) throw new Error('Pest identification failed');
            return await response.json();
        } catch (error) {
            console.error('Error identifying pest:', error);
            return {
                error: true,
                message: 'Không thể nhận diện côn trùng. Vui lòng thử lại sau.'
            };
        }
    },

    async getAll() {
        try {
            const response = await fetch(`${WP3_BASE_URL}/pests/`);
            if (!response.ok) throw new Error('Pests API failed');
            return await response.json();
        } catch (error) {
            console.error('Error fetching pests:', error);
            return [];
        }
    }
};

// ==================== ANALYTICS API ====================
const AnalyticsAPI = {
    async getSHI(seasonId) {
        try {
            const response = await fetch(`${WP3_BASE_URL}/analytics/shi/${seasonId}`);
            if (!response.ok) throw new Error('SHI API failed');
            return await response.json();
        } catch (error) {
            console.error('Error fetching SHI:', error);
            return {
                shi_score: 0,
                status: 'Không có dữ liệu',
                weather_score: 0,
                care_score: 0,
                growth_score: 0
            };
        }
    },

    async getYieldPrediction(seasonId) {
        try {
            const response = await fetch(`${WP3_BASE_URL}/analytics/yield-prediction/${seasonId}`);
            if (!response.ok) throw new Error('Yield prediction failed');
            return await response.json();
        } catch (error) {
            console.error('Error fetching yield prediction:', error);
            return null;
        }
    }
};

// ==================== WARNINGS API ====================
const WarningsAPI = {
    async getActive() {
        try {
            const response = await fetch(`${WP3_BASE_URL}/warnings/active`);
            if (!response.ok) throw new Error('Warnings API failed');
            return await response.json();
        } catch (error) {
            console.error('Error fetching warnings:', error);
            return [];
        }
    }
};

// ==================== AI ASSISTANT API ====================
const AIAssistantAPI = {
    async chat(message) {
        try {
            const response = await fetch(`${WP3_BASE_URL}/ai/chat`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ message: message })
            });

            if (!response.ok) throw new Error('AI chat failed');
            return await response.json();
        } catch (error) {
            console.error('Error in AI chat:', error);
            return {
                response: 'Xin lỗi, tôi không thể trả lời lúc này. Vui lòng thử lại sau.'
            };
        }
    }
};

// ==================== CARE LOGS API ====================
const CareLogsAPI = {
    async getBySeason(seasonId) {
        try {
            const response = await fetch(`${WP3_BASE_URL}/care-logs/season/${seasonId}`);
            if (!response.ok) throw new Error('Care logs API failed');
            return await response.json();
        } catch (error) {
            console.error('Error fetching care logs:', error);
            return [];
        }
    },

    async create(careLogData) {
        try {
            const response = await fetch(`${WP3_BASE_URL}/care-logs/`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(careLogData)
            });
            if (!response.ok) throw new Error('Create care log failed');
            return await response.json();
        } catch (error) {
            console.error('Error creating care log:', error);
            return null;
        }
    }
};

// ==================== UTILITY FUNCTIONS ====================

// Format date to Vietnamese locale
function formatDateVN(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('vi-VN', {
        day: '2-digit',
        month: '2-digit',
        year: 'numeric'
    });
}

// Get status badge color
function getStatusColor(status) {
    const colors = {
        'healthy': '#4CAF50',
        'warning': '#ff9800',
        'critical': '#f44336',
        'good': '#4CAF50',
        'moderate': '#ff9800',
        'poor': '#f44336'
    };
    return colors[status] || '#999';
}

// Export for use in other scripts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        WeatherAPI,
        CropsAPI,
        PestsAPI,
        AnalyticsAPI,
        WarningsAPI,
        AIAssistantAPI,
        CareLogsAPI
    };
}
