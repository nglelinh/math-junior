---
layout: thtt_article
title: "Số, lệnh và hình"
slug: "01-so-lenh-va-hinh"
section: "Nói chuyện với các bạn trẻ yêu toán"
author: "Nguyễn Cảnh Toàn"
issue: 143
month: "5–6"
year: 1985
magazine_pages: "2–3"
lang: vi
permalink: /thtt/143/01-so-lenh-va-hinh/
---

Ở báo *Toán học và Tuổi trẻ*, số 5 (139), năm 1984 trong bài: «Số và lệnh», tôi đã giới thiệu với các bạn một cách nhìn mới về tích hai số thực, ví dụ như tích $3 \cdot 4 = 12$ thì nhìn «$3$» là một lệnh $L$, «$4$» là vật chịu lệnh $V$ và «$12$» kết quả $Q$ sau khi lệnh đã thi hành. Với cách nhìn đó thì tích của hai lệnh lấy theo một thứ tự nào đó là một lệnh duy nhất cho kết quả giống y như khi thực hiện hai lệnh đã cho theo thứ tự đã cho, như tích của hai lệnh «$3$» và «$5$» là lệnh «$15$». Sau đó, chúng ta đã mở rộng $L, V, Q$ ra ngoài phạm vi các số thực, đến các cặp số thực để có những lệnh $L$ gồm hai cặp số thực sắp thành một bảng $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$.

Đem lệnh $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ áp dụng vào cặp số thực $(x, y)$ thì được cặp số thực $(ax + by, cx + dy)$. Trong phạm vi các lệnh dạng $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$, chúng ta đã thấy xuất hiện nhiều điều kỳ lạ. Đọc bài báo trên, chắc các bạn thấy những điều kỳ lạ ấy cũng rất dễ hiểu. Nếu dò theo các đẳng thức đã dẫn đến các điều kỳ lạ đó, thì bản thân mỗi đẳng thức và việc chuyển từ đẳng thức này qua đẳng thức sau là rất rõ ràng. Nhưng nếu ta tự đặt câu hỏi: «Tại sao lại mở rộng từ số sang cặp số mà không mở rộng theo hướng khác? Bản chất của các phần tử kỳ lạ như lũy linh, lũy đẳng là gì?» thì thấy rằng còn nhiều điều chưa «dễ hiểu» và chưa «thỏa mãn». «Dễ hiểu»; «dễ thỏa mãn» là một bệnh tối kỵ đối với những nhà khoa học nói chung, toán học nói riêng. Trong lịch sử toán học, đã có nhiều phát minh quan trọng nảy sinh từ những vấn đề tưởng chừng như đã quá rõ ràng, quá đầy đủ, tưởng chừng như mọi màn bí mật đã được vén lên. Có được những phát minh như vậy là nhờ những bộ óc rất «khó tính», rất không «dễ thỏa mãn». Rèn luyện cho mình một bộ óc như vậy thật là cần nếu như bạn muốn sau này trở thành một nhà toán học. Chính vì vậy mà sau bài: «Số và lệnh» chúng ta còn phải tiếp tục trao đổi.

Nào, bây giờ chúng ta hãy cố trả lời hai câu hỏi đặt ra trên kia. Chúng ta đều biết nếu cho một trục số thì có một sự tương ứng một đối một giữa các số thực và các điểm trên trục số đó. Nếu $O$ là gốc tọa độ trên trục số đó thì ta cũng có thể nói có một tương ứng một đối một giữa các số thực và các vectơ gốc $O$ trên trục số đó. Bây giờ thì ta có thể nhìn tích $3 \cdot 4 = 12$ khác đi một chút: «$3$» là lệnh $L$, vectơ $\overrightarrow{OM}$ là vật $V$ và vectơ $\overrightarrow{ON}$ là kết quả $Q$ (hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/143/figures/fig-01-h1.svg' | relative_url }}" alt="Hình 1: Trục số minh họa 3 nhân vectơ OM bằng vectơ ON">
  <figcaption>Hình 1: $(3 \cdot \overrightarrow{OM} = \overrightarrow{ON})$</figcaption>
</figure>

Một điều cũng khá tự nhiên là từ các vectơ trên trục số, ta mở rộng ra các vectơ trong mặt phẳng (hình 2). Khi đó ứng với mỗi vectơ trong mặt phẳng ta có một cặp hai số thực như vectơ $\overrightarrow{OM}$ ở (hình 2) ứng với hai số thực $(m, n)$. Cho nên việc mở rộng từ số thực sang cặp số thực ứng với việc làm khá tự nhiên là từ vectơ trên trục số chuyển sang vectơ trong mặt phẳng. Mỗi lệnh dạng $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ biến vectơ $\overrightarrow{OM}$ có tọa độ $(m, n)$ thành vectơ $\overrightarrow{ON}$ có tọa độ $(am + bn, cm + dn)$. Nếu $b = c = 0$ và $a = d$ thì $\overrightarrow{ON}$ có tọa độ là $(am, an)$, tức $\overrightarrow{ON} = a \cdot \overrightarrow{OM}$ cho nên lệnh $\begin{pmatrix} a & 0 \\ 0 & a \end{pmatrix}$ đồng nhất với lệnh $a$. Bản chất của những điều kỳ lạ cũng rất rõ ràng. Lệnh $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ biến vectơ $\overrightarrow{OM}$ thành vectơ có tọa độ $(n, 0)$ (hình 3). Đó là vectơ $\overrightarrow{ON}$ mà ta có được bằng cách chiếu vuông góc $\overrightarrow{OM}$ xuống trục tung để có vectơ $\overrightarrow{OM'}$ rồi quay $\overrightarrow{OM'}$ đi $90^\circ$ theo chiều kim đồng hồ (hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/143/figures/fig-01-h2.svg' | relative_url }}" alt="Hình 2: Vectơ OM(m, n) và vectơ ON trong mặt phẳng tọa độ">
  <figcaption>Hình 2</figcaption>
</figure>

Vậy lệnh $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ là tích của hai lệnh: «chiếu xuống trục tung» và «quay đi $90^\circ$ theo chiều kim đồng hồ», lấy theo thứ tự đó. Áp dụng lệnh $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}^2$ vào $\overrightarrow{OM}$ tức là áp dụng lệnh $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ vào $\overrightarrow{ON}$ (hình 3) và hiển nhiên là được vectơ $\vec{0}$. Tiếp tục áp dụng lệnh $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ vào cho vectơ $\vec{0}$ thì dĩ nhiên vẫn có kết quả là vectơ $\vec{0}$. Vì vậy $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}^n = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}$ với mọi số tự nhiên $n \ge 2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/143/figures/fig-01-h3.svg' | relative_url }}" alt="Hình 3: Phép chiếu OM xuống trục tung thành OM' rồi quay 90 độ theo chiều kim đồng hồ thành ON">
  <figcaption>Hình 3</figcaption>
</figure>

Lệnh $\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ biến vectơ $\overrightarrow{OM}$ thành hình chiếu vuông góc của nó xuống trục hoành; lại áp dụng tiếp lệnh đó vào hình chiếu này thì ta vẫn được hình chiếu đó. Chính vì vậy mà $\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}^n = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ với mọi số tự nhiên $n \ge 1$. Lệnh $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ biến vectơ $\overrightarrow{OM}$ có tọa độ $(m, n)$ thành vectơ $\overrightarrow{ON}$ có tọa độ $(-n; m)$. Vậy $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ chính là lệnh «quay vectơ $\overrightarrow{OM}$ đi $90^\circ$ ngược chiều kim đồng hồ» (hình 4). Thực hiện liên tiếp hai lệnh đó chính là quay $180^\circ$ cho nên $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}^2 = -1$. Vậy $i^2 = -1$ có nghĩa là quay $90^\circ$ liên tiếp hai lần thì cũng như quay $180^\circ$. Lệnh $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ biến vectơ $\overrightarrow{OM}(m, n)$ thành vectơ $\overrightarrow{ON}(n, m)$ là vectơ đối xứng với $\overrightarrow{OM}$ qua phân giác thứ nhất. Thực hiện liên tiếp hai phép đối xứng đó vào $\overrightarrow{OM}$ thì dĩ nhiên lại được $\overrightarrow{OM}$ nên $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}^2 = 1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/143/figures/fig-01-h4.svg' | relative_url }}" alt="Hình 4: Phép quay vectơ OM(m, n) đi 90 độ ngược chiều kim đồng hồ thành ON(-n, m)">
  <figcaption>Hình 4</figcaption>
</figure>

Bản chất mọi sự việc kỳ lạ lại trở thành rõ ràng. Bạn có thể dựa theo những ý kiến trên đây mà tự mình phát triển đi xa hơn.
