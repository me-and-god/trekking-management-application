"use server";

export default async function Home() {

  const response = await fetch("http://127.0.0.1:8000/")
  const result = await response.json()



  return (
   <div>
      Hello trekkers 😊

      {
        <div>
          {result.Status}
        </div>
      }
   </div>
  );
}
