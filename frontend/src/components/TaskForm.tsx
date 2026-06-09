import React, { useState } from 'react';
import { TextField, Button, Box, Typography } from '@mui/material';
import { createTask, Task } from '../services/api';

interface TaskFormProps {
  onTaskCreated: () => void;
}

const TaskForm: React.FC<TaskFormProps> = ({ onTaskCreated }) => {
  const [description, setDescription] = useState('');
  const [completionDate, setCompletionDate] = useState('');
  const [responsible, setResponsible] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const newTask: Task = {
      description,
      completion_date: completionDate,
      responsible,
    };
    try {
      await createTask(newTask);
      setDescription('');
      setCompletionDate('');
      setResponsible('');
      onTaskCreated();
    } catch (error) {
      console.error('Error creating task:', error);
    }
  };

  return (
    <Box component="form" onSubmit={handleSubmit} sx={{ mb: 4 }}>
      <Typography variant="h6" gutterBottom>Create New Task</Typography>
      <TextField
        fullWidth
        label="Description"
        value={description}
        onChange={(e) => setDescription(e.target.value)}
        margin="normal"
        required
      />
      <TextField
        fullWidth
        label="Completion Date"
        type="date"
        value={completionDate}
        onChange={(e) => setCompletionDate(e.target.value)}
        margin="normal"
        InputLabelProps={{ shrink: true }}
        required
      />
      <TextField
        fullWidth
        label="Responsible"
        value={responsible}
        onChange={(e) => setResponsible(e.target.value)}
        margin="normal"
        required
      />
      <Button type="submit" variant="contained" color="primary" sx={{ mt: 2 }}>
        Create Task
      </Button>
    </Box>
  );
};

export default TaskForm;
