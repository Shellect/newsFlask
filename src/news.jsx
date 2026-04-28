import { useEffect, useState } from 'react';

export default function () {
    const [data, setData] = useState(null);
    useEffect(() => {
        fetch("/api/v1/news")
            .then(res => res.json())
            .then(result => {
                setData(result);
            });
    }, []);
    let rows = "Wait";
    if (data) {
        rows = data.map((row, i) => <tr key={i}>
            <td>{row.title}</td>
            <td>{row.text}</td>
            <td>{row.author}</td>
            <td>{row.date}</td>
        </tr>);
    }
    return (
        <table className="table">
            <thead>
                <tr>
                    <th>Title</th>
                    <th>Text</th>
                    <th>Author</th>
                    <th>Date</th>
                </tr>
            </thead>
            <tbody>
                {rows}
            </tbody>
        </table>
    );
}