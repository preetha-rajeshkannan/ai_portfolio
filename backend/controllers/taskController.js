const Task = require('../models/taskModel');

// GET /api/tasks?status=completed|incomplete&dueSort=asc|desc&dueBefore=YYYY-MM-DD&dueAfter=YYYY-MM-DD
const getTasks = async (req, res) => {
  try {
    const { status, dueSort, dueBefore, dueAfter } = req.query;
    const filter = {};

    if (status === 'completed') filter.completed = true;
    else if (status === 'incomplete') filter.completed = false;

    if (dueBefore) filter.dueDate = { ...(filter.dueDate || {}), $lte: new Date(dueBefore) };
    if (dueAfter) filter.dueDate = { ...(filter.dueDate || {}), $gte: new Date(dueAfter) };

    let query = Task.find(filter);
    if (dueSort === 'asc') query = query.sort({ dueDate: 1 });
    if (dueSort === 'desc') query = query.sort({ dueDate: -1 });

    const tasks = await query.exec();
    res.json(tasks);
  } catch (err) {
    res.status(500).json({ message: err.message });
  }
};

const createTask = async (req, res) => {
  try {
    const { title, description, dueDate } = req.body;
    if (!title) return res.status(400).json({ message: 'Title is required' });

    const task = new Task({ title, description, dueDate: dueDate || null });
    await task.save();
    res.status(201).json(task);
  } catch (err) {
    res.status(500).json({ message: err.message });
  }
};

const updateTask = async (req, res) => {
  try {
    const updated = await Task.findByIdAndUpdate(req.params.id, req.body, { new: true });
    if (!updated) return res.status(404).json({ message: 'Task not found' });
    res.json(updated);
  } catch (err) {
    res.status(500).json({ message: err.message });
  }
};

const deleteTask = async (req, res) => {
  try {
    const removed = await Task.findByIdAndDelete(req.params.id);
    if (!removed) return res.status(404).json({ message: 'Task not found' });
    res.json({ message: 'Task deleted' });
  } catch (err) {
    res.status(500).json({ message: err.message });
  }
};

module.exports = { getTasks, createTask, updateTask, deleteTask };
