---
layout: thtt_article
title: "Bài toán J. Xilvextr"
slug: "12-bai-toan-j-xilvextr"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Hoàng Đức Tân"
issue: 199
month: "1"
year: 1994
magazine_pages: "16"
pages: "16"
lang: vi
permalink: /thtt/199/12-bai-toan-j-xilvextr/
---

Cuối thế kỉ 19, nhà toán học Anh nổi tiếng là J. Xilvextr (James Joseph Sylvester) đã đặt ra bài toán sau đây:

> *"Giả sử $S$ là một tập hợp hữu hạn điểm trên mặt phẳng sao cho tất cả các điểm của tập $S$ không nằm trên cùng $1$ đường thẳng. Vấn đề đặt ra là liệu có tồn tại một đường thẳng mà đường thẳng ấy chỉ đi qua đúng $2$ điểm của tập hợp $S$ hay không?"*

Hơn $40$ năm trôi qua mà bài toán của J. Xilvextr vẫn chưa được giải quyết, và sau gần nửa thế kỉ bài toán này vẫn được coi là một bài toán rất khó. Nhưng... đột nhiên bỗng xuất hiện một phương pháp rất độc đáo giải quyết bài toán đó. Phương pháp đó như sau.

Ta hãy kẻ tất cả các đường thẳng có thể có, đi qua từng cặp điểm của tập hợp $S$ (lẽ tất nhiên trong các đường thẳng kẻ được có thể có một số đường thẳng mà trên từng đường thẳng ấy sẽ có nhiều hơn $2$ điểm của tập hợp $S$). Ta xét tất cả các khoảng cách có thể có của một điểm bất kì (của tập $S$) đến các đường thẳng mà ta vừa kẻ được ở trên. Rõ ràng do tập $S$ hữu hạn, nên số các đường thẳng kẻ được cũng hữu hạn và do vậy số các khoảng cách có thể có cũng phải là hữu hạn. Giả sử $r$ là khoảng cách ngắn nhất trong số các khoảng cách có thể có đó ($r > 0$). Ta có thể chọn được $P$ là điểm của $S$ và $l$ là một đường thẳng trong số các đường thẳng mà ta đã kẻ ở trên, sao cho khoảng cách từ $P$ đến $l$ đúng bằng $r$. Ta sẽ chứng minh rằng trên đường thẳng $l$ chỉ có đúng $2$ điểm của tập hợp $S$.

Giả sử rằng trên đường thẳng $l$ có ít nhất là $3$ điểm của tập hợp $S$. Từ điểm $P$ ta hạ đường vuông góc $PA \perp l$ ($A$ là chân đường vuông góc). Rõ ràng là $A$ không phải là một điểm của tập $S$ (bởi vì, giả sử $A \in S$, khi đó rõ ràng là khoảng cách từ $A$ tới đường thẳng đi qua $P$ và một điểm $Y \in S$ nào đó nằm trên đường thẳng $l$ sẽ nhỏ hơn khoảng cách từ $P$ tới $l$; điều đó sẽ dẫn tới mâu thuẫn do ta chọn điểm $P$ và đường thẳng $l$ có khoảng cách đúng bằng $r$).

Do $A \notin S$ và do giả thiết trên $l$ có ít nhất là $3$ điểm của tập $S$, nên ta suy ra rằng trên đường thẳng $l$ về một phía nào đó của điểm $A$ sẽ có ít nhất là $2$ điểm của tập $S$ nằm trên đó. Ta kí hiệu $2$ trong số các điểm ấy là $X$ và $Y$ (xem hình vẽ) và ngoài ra ta sẽ kí hiệu $X$ là điểm gần $A$ hơn so với điểm $Y$. Kẻ đường thẳng đi qua $2$ điểm $P$ và $Y$. Dễ dàng chứng minh được rằng khoảng cách từ điểm $X$ tới đường thẳng $PY$ là bé hơn khoảng cách từ điểm $P$ tới đường thẳng $l$. Và điều đó cũng sẽ mâu thuẫn với cách chọn điểm $P$ và đường thẳng $l$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/199/figures/fig-15-bai-toan-sylvester.svg' | relative_url }}" alt="Minh họa chứng minh bài toán Sylvester-Gallai với đường thẳng l, điểm P, chân đường vuông góc A và hai điểm X, Y">
  <figcaption>Minh họa chứng minh bài toán J. Xilvextr</figcaption>
</figure>

Do đó trên đường thẳng $l$ chỉ có đúng $2$ điểm của tập hợp $S$ mà thôi. Bài toán đã được giải xong.

Lời giải bài toán J. Xilvextr ở trên thật rõ ràng, sáng sủa và hoàn toàn sơ cấp. Tuy nhiên bài toán tương tự trong không gian sau đây, thì liệu có thể giải được một cách "đơn giản" như trên hay không?

**Bài toán J. Xilvextr trong không gian:** *"Giả sử $S$ là một tập hợp hữu hạn điểm trong không gian sao cho tất cả các điểm của tập hợp $S$ không nằm trên cùng một mặt phẳng. Liệu có tồn tại một mặt phẳng, mà mặt phẳng ấy chỉ đi qua đúng $3$ điểm của tập hợp $S$ hay không?"*

*Bạn đọc thân mến! Lời giải của bài toán mở rộng vừa phát biểu, tòa soạn báo Toán học và Tuổi trẻ đang chờ đợi ở các bạn.*
