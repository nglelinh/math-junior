---
layout: thtt_article
title: "Phương án nào là tốt nhất"
slug: "05-phuong-an-nao-la-tot-nhat"
section: "Toán học và đời sống"
author: "Trần Vũ Thiệu"
issue: 143
month: "5–6"
year: 1985
magazine_pages: "12–13"
lang: vi
permalink: /thtt/143/05-phuong-an-nao-la-tot-nhat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/143/photos/toan-hoc-va-doi-song.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Toán học và đời sống">
</figure>

Toán học có nhiều ứng dụng thiết thực trong đời sống, cũng như trong các ngành kinh tế, kỹ thuật. Nhờ các công thức và phương trình toán học mà nhiều bài toán kinh tế kỹ thuật được phát biểu dưới dạng một bài toán toán học và có thể sử dụng các phương pháp toán học để giải quyết, nhiều khi khá nhanh chóng và thuận tiện. Dưới đây xin nêu một ví dụ cụ thể nảy sinh khi lập kế hoạch sản xuất trong ngành thủy điện, một ngành kinh tế kỹ thuật khá quen thuộc với cuộc sống hằng ngày của chúng ta.

Giả sử có một trạm phát thủy điện phục vụ nhu cầu tiêu thụ điện cho một vùng nào đó. Nhu cầu này thay đổi theo giờ trong ngày. Cho biết $q_i$ là nhu cầu tiêu thụ điện ở giờ thứ $i$ ($i = 1, 2, \dots, n = 24$), không mất tính tổng quát ta có thể xem như

$$q_1 \ge q_2 \ge \dots \ge q_n > 0$$

(nếu cần thì đánh số lại các mốc thời gian). Cho biết $P$ là công suất tối đa mà trạm có thể phát tại mỗi thời điểm. Vấn đề đặt ra là: hãy xác định chế độ làm việc cho trạm phát, nghĩa là xác định lượng điện phát ra $y_i$ ở giờ thứ $i$ sao cho thỏa mãn các yêu cầu sau đây:

1) $y_1 + y_2 + \dots + y_n = Q$: tổng lượng điện phát ra trong ngày là không đổi (tương ứng chẳng hạn với chi phí sản xuất từng ngày là cố định).

2) $0 \le y_i \le \min\{q_i, P\}$ với mọi $i = 1, 2, \dots, n$: lượng điện phát ra mỗi giờ không vượt quá nhu cầu tiêu thụ và công suất tối đa của trạm phát.

3) $q_1 - y_1 \ge q_2 - y_2 \ge \dots \ge q_n - y_n$: giờ nào có nhu cầu tiêu thụ điện năng lớn hơn phải chịu sự thiếu hụt về điện nhiều hơn.

4) $(q_1 - y_1) - (q_n - y_n) \to \min$: làm cực tiểu chênh lệch về sự thiếu hụt điện ở giờ cao điểm và giờ thấp điểm (san đều sự thiếu hụt điện).

Nói chung công suất phát tối đa $P < \max\{q_i\}$ và đại lượng $Q$ không đủ lớn, do đó lượng điện phát ra $y_i$ không đáp ứng đủ nhu cầu. Sự thiếu hụt này sẽ được bổ sung bằng các máy phát nhiệt điện (chạy máy nổ đi-ê-zen chẳng hạn). Các yêu cầu (3)–(4) chính là nhằm bảo đảm sự thiếu hụt điện diễn ra tương đối đồng đều ở các giờ, tạo điều kiện cho các máy phát nhiệt điện hoạt động được bình ổn hơn.

Bằng cách đổi biến số $x_i = q_i - y_i$, vấn đề nêu trên tương đương với bài toán: tìm các biến số $x_1, x_2, \dots, x_n$ thỏa mãn:

$$\begin{cases}
x_1 - x_n \to \min & (1) \\
x_1 + x_2 + \dots + x_n = A & (2) \\
x_1 \ge x_2 \ge \dots \ge x_n & (3) \\
p_i \le x_i \le q_i, \quad i = 1, 2, \dots, n. & (4)
\end{cases}$$

trong đó $A = q_1 + q_2 + \dots + q_n - Q$, $p_i = \max\{0,\; q_i - P\}$ với mọi $i = 1, 2, \dots, n$.

Sự tương đương ở đây hiểu theo nghĩa: $y_i$ là lời giải cần tìm khi và chỉ khi $x_i = q_i - y_i$ là lời giải của bài toán (1)–(4). (Bạn đọc có thể dễ dàng kiểm tra lại điều khẳng định này).

Bài toán (1)–(4) có dạng khá đặc biệt, nhờ đó ta có thể tìm được nhanh chóng lời giải của nó bằng một phương pháp riêng, rất đơn giản và độc đáo. Nội dung đại thể của phương pháp như sau:

Ta sẽ xác định từng bước giá trị cho các biến số bằng cách lúc đầu cho chúng ở mức nhỏ nhất, nghĩa là cho mỗi biến bằng cận dưới $p_i$ của nó, sau đó lần lượt tăng dần giá trị của chúng sao cho vẫn bảo đảm thỏa mãn các điều kiện ràng buộc của bài toán, biến nào đã có giá trị bằng cận trên $q_i$ của nó thì không cần tăng nữa. Do mục tiêu của ta là làm cực tiểu hiệu $x_1 - x_n$, nghĩa là ta muốn $x_n$ nhận giá trị càng lớn càng tốt và $x_1$ nhận giá trị càng nhỏ càng tốt, và do có điều kiện (3) nên ta sẽ ưu tiên tăng trước cho biến $x_n$ (và cho cả các biến đã có giá trị bằng nó), rồi lần lượt đến các biến khác có chỉ số nhỏ dần. Mỗi lần tăng thêm một lượng tối đa có thể được, lượng này do các điều kiện (2)–(4) quy định. Làm như vậy cho đến khi nào điều kiện (2) được thỏa mãn. Khi đó ta sẽ thu được lời giải của bài toán (1)–(4).

Để minh họa phương pháp vừa nêu, ta hãy xét một ví dụ bằng số đơn giản.

**Ví dụ:** Giải bài toán với $n = 8$, $P = 10$, $Q = 36$ và các $q_i$ như sau:

$$q_i = 15,\; 12,\; 11,\; 10,\; 7,\; 6,\; 3,\; 2.$$

Bài toán tương đương (1)–(4) có $A = \sum q_i - Q = 66 - 36 = 30$ và các $p_i = \max\{0,\; q_i - P\}$ như sau:

$$p_i = 5,\; 2,\; 1,\; 0,\; 0,\; 0,\; 0,\; 0.$$

Quá trình giải bài toán (1)–(4) được trình bày tóm tắt trong bảng sau đây (bảng 1):

*Bảng 1.*

| Bước $k$ | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $x_5$ | $x_6$ | $x_7$ | $x_8$ | $A - \sum x_i$ | Mức tăng |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 5 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 22 | 1 |
| 2 | 5 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 17 | 1 |
| 3 | 5 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 11 | 1 |
| 4 | 5 | 3 | 3 | 3 | 3 | 3 | 3 | 2 | 5 | 1 |
| 5 | 5 | 4 | 4 | 4 | 4 | 4 | 3 | 2 | 0 | Dừng |

Lời giải của bài toán (1)–(4) là:

$$x_i = 5,\; 4,\; 4,\; 4,\; 4,\; 4,\; 3,\; 2.$$

Trở lại biến $y_i$ ta thu được lời giải:

$$y_i = q_i - x_i = 10,\; 8,\; 7,\; 6,\; 3,\; 2,\; 0,\; 0.$$

Phương pháp giải nêu trên đây có thể minh họa một cách hình ảnh như sau: ta hãy tưởng tượng có một chiếc «thùng» đựng nước hình bậc thang gồm $n$ khoang thông với nhau. Mỗi khoang có tiết diện đáy là một đơn vị diện tích, đáy dưới cao $p_i$, đáy trên cao $q_i$ đơn vị dài. Hình 1 vẽ tiết diện bổ đứng của thùng. Thực chất của cách làm trên đây là ta đổ vào thùng một lượng nước bằng $A - \sum p_i$ qua khoang đầu (chỗ vẽ mũi tên), nước sẽ dồn về khoang cuối trước, theo nguyên tắc «nước chảy chỗ trũng». Khi đổ xong, mực nước ở các khoang sẽ cho ta lời giải của bài toán.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/143/figures/fig-05-h1.svg' | relative_url }}" alt="Hình 1: Tiết diện đứng của thùng đựng nước hình bậc thang minh họa bài toán quy hoạch tuyến tính">
  <figcaption>Hình 1: Tiết diện đứng của «thùng»</figcaption>
</figure>

Trên đây đã nêu ra một ví dụ thực tế đơn giản nhằm minh họa một lớp bài toán có tên gọi là bài toán *quy hoạch tuyến tính*. Tất nhiên, trong thực tiễn các bài toán gặp phải sẽ phức tạp hơn nhiều, lúc đó để giải chúng ta có thể vận dụng *lý thuyết quy hoạch*, một ngành toán học có nhiều ứng dụng trong thực tiễn.

---

> **THÔNG BÁO**
>
> Bắt đầu từ số 4 năm 1985 trở đi giá mỗi số báo THVTT là 3 đồng.
