---
layout: thtt_article
title: "Đi cà kheo"
slug: "10-di-ca-kheo"
section: "Truyện cu Khoai"
author: "Xuân Trung"
issue: 201
month: "3"
year: 1994
magazine_pages: "15"
pages: "15"
lang: vi
permalink: /thtt/201/10-di-ca-kheo/
---

Hai lớp 5A và 5B trường tôi có ít học sinh nên thầy hiệu trưởng đề nghị sát nhập thành một lớp gọi là lớp năm. Việc lập lại danh sách tưởng là chuyện đơn giản hóa ra lại gay go. Có bạn đề nghị tập hợp cả lớp lại, mỗi người viết họ tên của mình ra tờ giấy rồi nộp cho lớp trưởng mới. Lớp trưởng theo những tờ giấy đó sắp xếp lại danh sách. Chẳng hạn bạn An đứng trước bạn Bình... Các bạn giải thích rằng đó là kiểu sắp xếp *ABC* giống như trong cuốn từ điển vậy.

Cu Khoai nghe được chuyện bàn tán ầm ĩ bèn bảo tôi:

– Cậu bảo các bạn lấy sổ điểm của hai lớp trộn vào theo kiểu đi cà kheo là được ngay thôi mà.

– Cà kheo là thế nào? Mày đừng có đùa.

– Là dò từng bước như trong rạp xiếc ấy cậu ạ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/201/figures/fig-13-di-ca-kheo-tron.svg' | relative_url }}" alt="Sơ đồ trộn hai danh sách lớp 5A và lớp 5B thành lớp 5 mới">
  <figcaption>Sơ đồ trộn hai danh sách theo kiểu "đi cà kheo" (thuật toán trộn — Merge)</figcaption>
</figure>

Duyệt hai danh sách từ trên xuống dưới, mỗi lần lấy một người ở mỗi bên. Tên ai đứng trước thì đưa vào danh sách mới rồi lấy người tiếp theo ở lớp đó. Sớm muộn sẽ có một lớp hết người. Cuối cùng chỉ cần chép nốt những người còn lại vào danh sách mới là xong.

Thật là một ý kiến độc đáo. Trong chốc lát tôi đã viết xong chương trình *Cà kheo* bằng ngôn ngữ *Pascal* và giao cho cu Khoai theo đó mà lập ra danh sách mới.

Cu Khoai rất thích những chương trình viết bằng ngôn ngữ *Pascal*. Chỉ vài giây sau nó đã đưa nộp danh sách lớp 5 mới cho thầy hiệu trưởng.

```pascal
TYPE  st = string[10];

VAR   LOP5A : Array[1..35] of st;
      LOP5B : Array[1..20] of st;
      LOP5  : Array[1..55] of st;

PROCEDURE Ghep_lop;
  var i, j, k : integer;
Begin
  i := 1;  {Học sinh đầu tiên của 5A}
  j := 1;  {Học sinh đầu tiên của 5B}
  k := 0;  {Lúc đầu lớp ghép chưa có ai}

  While (i <= 35) AND (j <= 20) do
    Begin
      k := k + 1;  {Sẽ thêm 1 người cho lớp ghép}
      if LOP5A[i] < LOP5B[j] then
        begin
          LOP5[k] := LOP5A[i];  {Đưa vào lớp ghép}
          i := i + 1;           {Xét người tiếp theo của 5A}
        end
      else
        begin
          LOP5[k] := LOP5B[j];  {Đưa vào lớp ghép}
          j := j + 1;           {Xét người tiếp theo của 5B}
        end;
    End; {While}

  {Nếu 5A còn người thì đưa vào lớp ghép}
  While (i <= 35) do
    begin
      k := k + 1;
      LOP5[k] := LOP5A[i];
      i := i + 1;
    end;

  {Nếu 5B còn người thì đưa vào lớp ghép}
  While (j <= 20) do
    begin
      k := k + 1;
      LOP5[k] := LOP5B[j];
      j := j + 1;
    end;

  {Lớp ghép sẽ có tổng cộng k học sinh}
End; {Ghep_lop}
```
