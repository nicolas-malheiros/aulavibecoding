import axios from 'axios';

const API_URL = 'http://localhost:8000';

export interface Task {
  id?: string;
  description: string;
  completion_date: string;
  responsible: string;
  creation_date?: string;
}

export const createTask = async (task: Task): Promise<Task> => {
  const response = await axios.post(`${API_URL}/tasks`, task);
  return response.data;
};

export const getTasks = async (): Promise<Task[]> => {
  const response = await axios.get(`${API_URL}/tasks`);
  return response.data;
};
