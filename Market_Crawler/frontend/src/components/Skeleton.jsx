// 載入佔位符：形狀與真實內容對應，避免版面跳動。
function Bar({ w = "w-full", h = "h-3", extra = "" }) {
  return <div className={`skeleton rounded ${w} ${h} ${extra}`} />;
}

function Card({ children }) {
  return (
    <div className="bg-panel rounded-lg p-3 border border-line space-y-2">
      {children}
    </div>
  );
}

export default function ReportSkeleton() {
  return (
    <div className="animate-fade-in space-y-0">
      {/* 美股大盤 */}
      <div className="px-4 py-5 border-b border-line">
        <Bar w="w-20" h="h-3" extra="mb-3" />
        <div className="grid grid-cols-3 gap-2">
          {[0,1,2].map(i => (
            <Card key={i}>
              <Bar w="w-3/4" h="h-2.5" />
              <Bar w="w-full" h="h-5" />
              <Bar w="w-1/2" h="h-2" />
            </Card>
          ))}
        </div>
        <Bar w="w-2/3" h="h-2.5" extra="mt-3" />
      </div>
      {/* 總體經濟 */}
      <div className="px-4 py-5 border-b border-line">
        <Bar w="w-20" h="h-3" extra="mb-3" />
        <div className="grid grid-cols-2 gap-2">
          {[0,1,2,3].map(i => (
            <Card key={i}>
              <Bar w="w-3/4" h="h-2.5" />
              <Bar w="w-1/2" h="h-5" />
            </Card>
          ))}
        </div>
      </div>
      {/* 持股 */}
      <div className="px-4 py-5 border-b border-line">
        <Bar w="w-24" h="h-3" extra="mb-3" />
        <div className="space-y-3">
          {[0,1,2,3].map(i => (
            <div key={i} className="flex justify-between items-center py-1">
              <div className="space-y-1.5">
                <Bar w="w-16" h="h-3" />
                <Bar w="w-28" h="h-2.5" />
              </div>
              <div className="space-y-1.5 items-end flex flex-col">
                <Bar w="w-16" h="h-3" />
                <Bar w="w-10" h="h-2.5" />
              </div>
            </div>
          ))}
        </div>
      </div>
      {/* 新聞 */}
      <div className="px-4 py-5 border-b border-line">
        <Bar w="w-20" h="h-3" extra="mb-3" />
        <div className="space-y-3">
          {[0,1,2].map(i => (
            <Card key={i}>
              <Bar w="w-4/5" h="h-3.5" />
              <Bar w="w-full" h="h-2.5" />
              <Bar w="w-3/4" h="h-2.5" />
              <Bar w="w-1/3" h="h-2" />
            </Card>
          ))}
        </div>
      </div>
    </div>
  );
}
