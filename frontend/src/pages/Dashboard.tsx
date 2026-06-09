import React, { useEffect, useState } from 'react';
import { Container, Typography, Box } from '@mui/material';
import TaskForm from '../components/TaskForm';
import TaskList from '../components/TaskList';
import { getTasks, Task } from '../services/api';

const Dashboard: React.FC = () => {
  const [tasks, setTasks] = useState<Task[]>([]);

  const fetchTasks = async () => {
    try {
      const fetchedTasks = await getTasks();
      setTasks(fetchedTasks);
    } catch (error) {
      console.error('Error fetching tasks:', error);
    }
  };

  useEffect(() => {
    fetchTasks();
  }, []);

  return (
    <Container maxWidth="md">
      <Box sx={{ my: 4 }}>
        <Typography variant="h4" component="h1" gutterBottom align="center">
          Task Management
        </Typography>
        <TaskForm onTaskCreated={fetchTasks} />
        <TaskList tasks={tasks} />
      </Box>
    </Container>
  );
};

export default Dashboard;
