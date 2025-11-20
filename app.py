import React, { useState } from 'react';
import { Play, RotateCcw, Check } from 'lucide-react';

const SudokuSolver = () => {
  const emptyGrid = Array(9).fill(null).map(() => Array(9).fill(0));
  
  // Example puzzle (0 represents empty cells)
  const examplePuzzle = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
  ];

  const [grid, setGrid] = useState(examplePuzzle.map(row => [...row]));
  const [originalGrid, setOriginalGrid] = useState(examplePuzzle.map(row => [...row]));
  const [solving, setSolving] = useState(false);
  const [solved, setSolved] = useState(false);

  const isValid = (board, row, col, num) => {
    // Check row
    for (let x = 0; x < 9; x++) {
      if (board[row][x] === num) return false;
    }

    // Check column
    for (let x = 0; x < 9; x++) {
      if (board[x][col] === num) return false;
    }

    // Check 3x3 box
    const startRow = row - (row % 3);
    const startCol = col - (col % 3);
    for (let i = 0; i < 3; i++) {
      for (let j = 0; j < 3; j++) {
        if (board[i + startRow][j + startCol] === num) return false;
      }
    }

    return true;
  };

  const solveSudoku = (board) => {
    for (let row = 0; row < 9; row++) {
      for (let col = 0; col < 9; col++) {
        if (board[row][col] === 0) {
          for (let num = 1; num <= 9; num++) {
            if (isValid(board, row, col, num)) {
              board[row][col] = num;
              
              if (solveSudoku(board)) {
                return true;
              }
              
              board[row][col] = 0;
            }
          }
          return false;
        }
      }
    }
    return true;
  };

  const handleSolve = () => {
    setSolving(true);
    const newGrid = grid.map(row => [...row]);
    
    setTimeout(() => {
      if (solveSudoku(newGrid)) {
        setGrid(newGrid);
        setSolved(true);
      } else {
        alert('No solution exists for this puzzle!');
      }
      setSolving(false);
    }, 100);
  };

  const handleReset = () => {
    setGrid(originalGrid.map(row => [...row]));
    setSolved(false);
  };

  const handleClear = () => {
    const cleared = emptyGrid.map(row => [...row]);
    setGrid(cleared);
    setOriginalGrid(cleared);
    setSolved(false);
  };

  const handleCellChange = (row, col, value) => {
    if (solving) return;
    
    const num = parseInt(value) || 0;
    if (num >= 0 && num <= 9) {
      const newGrid = grid.map(r => [...r]);
      newGrid[row][col] = num;
      setGrid(newGrid);
      
      const newOriginal = originalGrid.map(r => [...r]);
      newOriginal[row][col] = num;
      setOriginalGrid(newOriginal);
      setSolved(false);
    }
  };

  const getCellColor = (row, col) => {
    if (originalGrid[row][col] !== 0) {
      return 'bg-blue-50 font-bold text-blue-900';
    }
    if (solved && grid[row][col] !== 0) {
      return 'bg-green-50 text-green-700';
    }
    return 'bg-white';
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-100 to-blue-100 p-8">
      <div className="max-w-2xl mx-auto">
        <div className="bg-white rounded-2xl shadow-2xl p-8">
          <h1 className="text-4xl font-bold text-center mb-2 text-gray-800">
            Sudoku Solver
          </h1>
          <p className="text-center text-gray-600 mb-6">
            Enter your puzzle or use the example, then click Solve
          </p>

          <div className="mb-6 inline-block border-4 border-gray-800 rounded-lg overflow-hidden">
            {grid.map((row, rowIndex) => (
              <div key={rowIndex} className="flex">
                {row.map((cell, colIndex) => (
                  <input
                    key={`${rowIndex}-${colIndex}`}
                    type="text"
                    maxLength="1"
                    value={cell === 0 ? '' : cell}
                    onChange={(e) => handleCellChange(rowIndex, colIndex, e.target.value)}
                    disabled={solving}
                    className={`w-12 h-12 text-center text-lg border border-gray-300 focus:outline-none focus:ring-2 focus:ring-blue-500 ${getCellColor(rowIndex, colIndex)}
                      ${colIndex % 3 === 2 && colIndex !== 8 ? 'border-r-2 border-r-gray-800' : ''}
                      ${rowIndex % 3 === 2 && rowIndex !== 8 ? 'border-b-2 border-b-gray-800' : ''}
                      ${solving ? 'cursor-not-allowed' : 'cursor-text'}`}
                  />
                ))}
              </div>
            ))}
          </div>

          <div className="flex gap-3 justify-center">
            <button
              onClick={handleSolve}
              disabled={solving || solved}
              className="flex items-center gap-2 bg-gradient-to-r from-green-500 to-green-600 text-white px-6 py-3 rounded-lg font-semibold hover:from-green-600 hover:to-green-700 disabled:opacity-50 disabled:cursor-not-allowed transition-all shadow-lg hover:shadow-xl"
            >
              <Play size={20} />
              {solving ? 'Solving...' : 'Solve'}
            </button>

            <button
              onClick={handleReset}
              disabled={solving || !solved}
              className="flex items-center gap-2 bg-gradient-to-r from-blue-500 to-blue-600 text-white px-6 py-3 rounded-lg font-semibold hover:from-blue-600 hover:to-blue-700 disabled:opacity-50 disabled:cursor-not-allowed transition-all shadow-lg hover:shadow-xl"
            >
              <RotateCcw size={20} />
              Reset
            </button>

            <button
              onClick={handleClear}
              disabled={solving}
              className="flex items-center gap-2 bg-gradient-to-r from-gray-500 to-gray-600 text-white px-6 py-3 rounded-lg font-semibold hover:from-gray-600 hover:to-gray-700 disabled:opacity-50 disabled:cursor-not-allowed transition-all shadow-lg hover:shadow-xl"
            >
              Clear
            </button>
          </div>

          {solved && (
            <div className="mt-6 p-4 bg-green-100 border-2 border-green-500 rounded-lg flex items-center gap-3 text-green-800">
              <Check size={24} />
              <span className="font-semibold">Puzzle solved successfully!</span>
            </div>
          )}

          <div className="mt-8 p-4 bg-gray-50 rounded-lg">
            <h3 className="font-semibold text-gray-700 mb-2">How it works:</h3>
            <ul className="text-sm text-gray-600 space-y-1">
              <li>• <strong>Backtracking Algorithm:</strong> Tries numbers 1-9 in empty cells</li>
              <li>• <strong>Validation:</strong> Checks row, column, and 3×3 box constraints</li>
              <li>• <strong>Blue cells:</strong> Original puzzle numbers</li>
              <li>• <strong>Green cells:</strong> Solved numbers</li>
              <li>• Edit any cell to create your own puzzle</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  );
};

export default SudokuSolver;
