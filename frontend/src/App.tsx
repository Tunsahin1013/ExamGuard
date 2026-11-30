import {useEffect,useState} from 'react'
type Exam={id:number;title:string;duration_minutes:number;is_published:boolean}
type Event={id:number;attempt_id:number;event_type:string;severity:string;risk_score:number;details:string|null;reviewed:boolean}
const API='http://localhost:8000'
export default function App(){
 const [exams,setExams]=useState<Exam[]>([]),[events,setEvents]=useState<Event[]>([])
 const [title,setTitle]=useState('Bài kiểm tra minh họa'),[duration,setDuration]=useState(45),[status,setStatus]=useState('Đang kết nối API...')
 async function load(){try{const [a,b]=await Promise.all([fetch(API+'/api/exams'),fetch(API+'/api/proctor-events')]);if(!a.ok||!b.ok)throw Error();setExams(await a.json());setEvents(await b.json());setStatus('Đã kết nối ExamGuard API')}catch{setStatus('Chưa kết nối API – khởi động backend tại cổng 8000')}}
 useEffect(()=>{load()},[])
 async function create(e:React.FormEvent){e.preventDefault();const r=await fetch(API+'/api/exams',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({title,duration_minutes:duration})});if(r.ok){setTitle('');load()}else setStatus('Không tạo được kỳ thi')}
 return <main><header><div><small>ONLINE EXAM · AI PROCTORING</small><h1>Exam<span>Guard</span></h1><p>Quản lý thi trực tuyến tích hợp xác thực khuôn mặt</p></div><label>{status}</label></header>
 <section className="stats"><article><small>KỲ THI</small><b>{exams.length}</b></article><article><small>CẢNH BÁO AI</small><b>{events.length}</b></article><article><small>ĐÃ XEM XÉT</small><b>{events.filter(x=>x.reviewed).length}</b></article></section>
 <section><h2>Tạo kỳ thi</h2><form onSubmit={create}><input value={title} onChange={e=>setTitle(e.target.value)} required placeholder="Tên kỳ thi"/><input type="number" min="1" max="300" value={duration} onChange={e=>setDuration(Number(e.target.value))}/><button>Tạo kỳ thi</button></form></section>
 <section><h2>Danh sách kỳ thi</h2>{exams.length===0?<p>Chưa có kỳ thi.</p>:exams.map(x=><div className="item" key={x.id}><b>{x.title}</b><span>{x.duration_minutes} phút · #{x.id}</span></div>)}</section>
 <section><h2>Cảnh báo giám thị</h2><p>AI chỉ cảnh báo dấu hiệu bất thường; giám thị là người xem xét và kết luận.</p>{events.length===0?<p>Chưa có sự kiện.</p>:events.map(x=><div className="item" key={x.id}><b>{x.event_type}</b><span>{x.severity} · rủi ro {x.risk_score} · {x.reviewed?'Đã xem':'Chờ xem'}</span></div>)}</section>
 <footer>ExamGuard · MVP học thuật</footer></main>
}
