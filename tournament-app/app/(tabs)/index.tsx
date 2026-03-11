import React, { useState, useEffect } from 'react';
import { View, Text, Button, FlatList, TextInput, StyleSheet } from 'react-native';

export default function App() {
  const [tournaments, setTournaments] = useState<{ id: number; name: string }[]>([]);
  const [newName, setNewName] = useState('');
  const [message, setMessage] = useState('');

  const API_URL = 'http://192.168.1.4:8000'; // Your PC's local IP

  // Fetch tournaments
  const fetchTournaments = async () => {
    try {
      const response = await fetch(`${API_URL}/tournaments`);
      const data = await response.json();
      setTournaments(data);
    } catch (err) {
      console.log('Error fetching tournaments:', err);
      setMessage('Could not fetch tournaments. Check backend.');
    }
  };

  // Create tournament
  const createTournament = async () => {
    if (!newName.trim()) {
      setMessage('Tournament name cannot be empty!');
      return;
    }

    try {
      const response = await fetch(`${API_URL}/tournaments`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ name: newName }),
      });

      if (response.ok) {
        const data = await response.json();
        console.log('Created:', data);
        setNewName('');
        fetchTournaments(); // Refresh list
        setMessage(`✅ Tournament "${data.name}" created successfully!`);
      } else {
        const errorData = await response.json();
        setMessage(`❌ Error: ${JSON.stringify(errorData)}`);
      }
    } catch (err) {
      console.log('Error creating tournament:', err);
      setMessage('❌ Could not create tournament. Check backend.');
    }
  };

  useEffect(() => {
    fetchTournaments();
  }, []);

  return (
    <View style={styles.container}>
      <Text style={styles.title}>🏆 Tournament List</Text>

      {tournaments.length === 0 ? (
        <Text style={styles.noItems}>No tournaments yet. Add one below!</Text>
      ) : (
        <FlatList
          style={{ flexGrow: 0 }}
          data={tournaments}
          keyExtractor={(item) => item.id.toString()}
          renderItem={({ item }) => <Text style={styles.item}>{item.name}</Text>}
        />
      )}

      {message ? <Text style={styles.message}>{message}</Text> : null}

      <TextInput
        style={styles.input}
        placeholder="Enter tournament name"
        value={newName}
        onChangeText={setNewName}
      />

      <Button title="Create Tournament" onPress={createTournament} />
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, padding: 20, marginTop: 40 },
  title: { fontSize: 24, fontWeight: 'bold', marginBottom: 20 },
  item: { fontSize: 18, paddingVertical: 5, borderBottomWidth: 1, borderBottomColor: '#ccc' },
  input: { borderWidth: 1, borderColor: '#ccc', padding: 10, marginVertical: 10 },
  noItems: { fontSize: 16, fontStyle: 'italic', color: '#555', marginBottom: 10 },
  message: { fontSize: 16, marginBottom: 10, color: '#007700' },
});