---
layout: thtt_article
title: "Ứng dụng của bất phương trình trong một tình huống thực tế"
slug: "05-ung-dung-cua-bat-phuong-trinh-trong-tinh-huong-thuc-te"
section: "Diễn đàn dạy học toán"
author: "Phan Thế Hải (GV CĐSP Bà Rịa - Vũng Tàu, Bà Rịa - Vũng Tàu)"
issue: 533
month: 11
year: 2021
magazine_pages: "17–21"
pages: "17–21"
lang: vi
permalink: /thtt/533/05-ung-dung-cua-bat-phuong-trinh-trong-tinh-huong-thuc-te/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/533/photos/sec-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán theo chương trình và SGK mới">
</figure>

Như chúng ta đều biết, trong đa số các cuộc thi hiện nay thì số lượng thành viên trong Ban giám khảo thường từ $2$ thành viên trở lên. Chẳng hạn, các bài thi của học sinh ở trường có $2$ giám khảo chấm, các cuộc thi trên truyền hình thường có từ $3$ đến $5$ giám khảo, vv...

Điểm của thí sinh trong các cuộc thi thường được cho theo thang điểm $10$ hoặc $100$ và điểm trung bình chung ($TBC$) của các thành viên trong Ban giám khảo được lấy làm kết quả điểm cho thí sinh. Trong thực tế, đã có tình trạng một giám khảo nào đó cho điểm quá cao hoặc cho điểm quá thấp so với điểm của các thành viên còn lại. Chẳng hạn, trong cuộc thi văn nghệ tại một trường học, điểm của $5$ thành viên trong Ban giám khảo lần lượt là $70$ điểm, $73$ điểm, $76$ điểm, $82$ điểm và $95$ điểm. Người cho điểm cao nhất và người cho điểm thấp nhất lệch nhau đến $25$ điểm. Điều này có thể được giải thích bằng nhiều lý do như xuất phát từ quan điểm đánh giá của người chấm, nhất là những cuộc thi có nội dung chấm lại dựa nhiều vào cảm tính; xuất phát từ quan hệ cá nhân và thậm chí là xuất phát từ một động cơ nào đó, ...

Để tránh tình trạng đã nêu ở trên, trong một số cuộc thi, Ban tổ chức đã ra điều kiện như sau: Khi tính điểm $TBC$ của các giám khảo, nếu điểm của một giám khảo nào đó lớn hơn hoặc nhỏ hơn $a$ điểm so với điểm $TBC$ thì điểm của giám khảo này sẽ bị loại. Lúc đó, điểm của thí sinh sẽ là điểm $TBC$ của những giám khảo còn lại. Điều kiện này được áp dụng liên tục trong quá trình tính điểm $TBC$ của một thí sinh.

Mặc dù điều kiện được đưa ra có vẻ đơn giản và trên thực tế, các trường hợp điểm chênh lệch nhau quá lớn cũng không nhiều nhưng xét về mặt lý thuyết, các trường hợp rắc rối và khó xử vẫn có thể xảy ra khi chúng ta áp dụng điều kiện nêu trên.

Trong bài viết này, chúng tôi sẽ phân tích các tình huống xảy ra đối với Ban giám khảo có $2$ hoặc $3$ thành viên. Trong suốt bài viết, chúng tôi quy ước điểm của các giám khảo $1$, giám khảo $2$, giám khảo $3$, ... tương ứng lần lượt là $x_1, x_2, x_3, \dots$ và thỏa mãn $0 \le x_1 \le x_2 \le x_3 \le \dots \le 100$. Điểm lệch được đưa ra để loại giám khảo nếu điểm của họ lớn hơn hoặc nhỏ hơn điểm $TBC$ được ký hiệu là $a$. Đối với các thí dụ cụ thể trong bài viết, nếu không đề cập đến $a$ thì $a$ luôn được hiểu là $10$.

## 1. Trường hợp Ban giám khảo có 2 thành viên

**a) Tình huống 1:** *Không có giám khảo nào bị loại sau lần tính điểm $TBC$ đầu tiên.*

Đối với tình huống này thì ta luôn có:
$$\frac{x_1 + x_2}{2} - a \le x_1 \le x_2 \le \frac{x_1 + x_2}{2} + a.$$

*Thí dụ:* Giám khảo $1$ cho $70$ điểm, giám khảo $2$ cho $80$ điểm, do đó điểm $TBC = 75$. Vì không có giám khảo nào lệch với điểm $TBC$ quá $\pm 10$ nên kết quả cuối cùng của thí sinh là $75$ điểm.

**b) Tình huống 2:** *Cả 2 giám khảo đều bị loại sau lần tính điểm $TBC$ đầu tiên.*

Đối với tình huống này thì ta luôn có
$$\begin{cases} x_1 < \dfrac{x_1 + x_2}{2} - a \\[6pt] x_2 > \dfrac{x_1 + x_2}{2} + a \end{cases}$$

*Thí dụ:* Giám khảo $1$ cho $70$ điểm, giám khảo $2$ cho $92$ điểm, do đó điểm $TBC = 81$. Do điểm của cả $2$ giám khảo lệch với điểm $TBC$ quá $\pm 10$ nên không có kết quả cuối cùng cho thí sinh. Đây rõ ràng là một tình huống khó xử đối với Ban tổ chức nếu họ chọn điểm lệch $a = 10$.

**Nhận xét.** *Không bao giờ xảy ra tình huống: Có một giám khảo bị loại và giám khảo kia thì không bị loại sau lần tính điểm $TBC$ đầu tiên.*

Thật vậy, do ta luôn có
$$x_1 < \frac{x_1 + x_2}{2} - a \Leftrightarrow x_2 > \frac{x_1 + x_2}{2} + a$$
nên nếu giám khảo $1$ bị loại thì giám khảo $2$ cũng bị loại và ngược lại (do điểm của cả $2$ giám khảo đều lệch với điểm $TBC$ hơn $a$ điểm).

## 2. Trường hợp Ban giám khảo có 3 thành viên

Trong phần 2 này, chúng tôi đặt $m = \dfrac{x_1 + x_2 + x_3}{3}$.

**a) Tình huống 1:** *Không có giám khảo nào bị loại sau lần tính điểm $TBC$ đầu tiên.*

Đối với tình huống này thì ta luôn có $m - a \le x_1 \le x_2 \le x_3 \le m + a$.

*Thí dụ:* Giám khảo $1$ cho $70$ điểm, giám khảo $2$ cho $75$ điểm, giám khảo $3$ cho $80$ điểm, do đó điểm $TBC = 75$. Vì không có giám khảo nào lệch với điểm $TBC$ quá $\pm 10$ nên kết quả cuối cùng của thí sinh là $75$ điểm.

**b) Tình huống 2:** *Có đúng một giám khảo bị loại sau lần tính điểm $TBC$ đầu tiên.*

Đây là một tình huống khá thú vị mà chúng ta sẽ thấy sau đây.

- Giả sử giám khảo $1$ bị loại, giám khảo $2$ và giám khảo $3$ không bị loại. Khi đó, ta có hệ bất phương trình $\begin{cases} 0 \le x_1 < m - a \\ m - a \le x_2 \le m + a \\ m - a \le x_3 \le m + a \end{cases}$. Do vậy,
$$\begin{cases} -m - a \le -x_2 \le -m + a \\ m - a \le x_3 \le m + a \end{cases} \Rightarrow -2a \le x_3 - x_2 \le 2a \Rightarrow \frac{x_2 + x_3}{2} - a \le x_2 \le x_3 \le \frac{x_2 + x_3}{2} + a.$$
Điều này chứng tỏ khi giám khảo $1$ bị loại thì việc tính điểm $TBC$ tiếp theo đối với giám khảo $2$ và giám khảo $3$ sẽ là một tình huống an toàn vì không còn giám khảo nào bị loại nữa. Điểm $TBC$ của giám khảo $2$ và giám khảo $3$ chính là điểm cuối cùng của thí sinh. Hơn nữa, trong tình huống này, chúng ta có nhận xét sau đây:

*Nhận xét.* Do $0 \le x_1 \le x_2 \le x_3 \le 100$ nên hiển nhiên ta luôn có $m < x_3 \le m + a$ (tức là $x_3$ luôn lớn hơn điểm $TBC$). Tuy nhiên, nếu $x_2$ không lớn hơn điểm $TBC$ tức là $m - a \le x_2 \le m$ thì ta có $\begin{cases} 0 \le x_1 < m - a \\ m - a \le x_2 \le m \\ m < x_3 \le m + a \end{cases}$ suy ra $x_1 + x_2 + x_3 < 3m = x_1 + x_2 + x_3$ là vô lý. Do vậy, $x_2$ cũng phải thỏa mãn $m < x_2 \le m + a$.

Tóm lại, nếu như giám khảo $1$ bị loại, giám khảo $2$ và giám khảo $3$ không bị loại thì điểm của giám khảo $1$ luôn nhỏ hơn $m - a$, còn giám khảo $2$ và giám khảo $3$ đều có điểm lớn hơn $m$. Hơn nữa, khi tính điểm $TBC$ đối với $2$ giám khảo còn lại là giám khảo $2$ và giám khảo $3$ thì sẽ không có giám khảo nào bị loại nữa.

*Thí dụ:* Giám khảo $1$ cho $70$ điểm, giám khảo $2$ cho $85$ điểm, giám khảo $3$ cho $88$ điểm, do đó điểm $TBC = 81$. Trong trường hợp này, điểm của giám khảo $1$ ít hơn điểm $TBC$ là $11$ điểm nên bị loại. Điểm cuối cùng của thí sinh sẽ là điểm $TBC$ của giám khảo $2$ và giám khảo $3$, tức là $\dfrac{85 + 88}{2} = 86,5$ điểm.

- Giả sử giám khảo $3$ bị loại, giám khảo $1$ và giám khảo $2$ không bị loại thì lý luận tương tự như trên ta cũng có kết luận sau: Điểm của giám khảo $3$ sẽ lớn hơn $m + a$ còn giám khảo $1$ và giám khảo $2$ đều có điểm nhỏ hơn $m$. Khi tính điểm $TBC$ đối với $2$ giám khảo còn lại là giám khảo $1$ và giám khảo $2$ thì sẽ không có giám khảo nào bị loại nữa.

*Thí dụ:* Giám khảo $1$ cho $70$ điểm, giám khảo $2$ cho $79$ điểm, giám khảo $3$ cho $91$ điểm, do đó điểm $TBC = 80$. Trong trường hợp này, điểm của giám khảo $3$ vượt quá điểm $TBC$ là $11$ điểm nên bị loại. Điểm cuối cùng của thí sinh sẽ là điểm $TBC$ của giám khảo $1$ và giám khảo $2$, tức là $\dfrac{70 + 79}{2} = 74,5$ điểm.

- Do điều kiện $0 \le x_1 \le x_2 \le x_3 \le 100$ nên không bao giờ xảy ra trường hợp chỉ có giám khảo $2$ bị loại.

**c) Tình huống 3:** *Có đúng 2 giám khảo bị loại sau lần tính điểm $TBC$ đầu tiên.*

- Giả sử giám khảo $1$ và giám khảo $2$ bị loại, khi đó ta có:
$$\text{hoặc là } \begin{cases} x_1 < m - a \\ x_2 < m - a \end{cases} \quad \text{hoặc là } \begin{cases} x_1 < m - a \\ x_2 > m + a \end{cases}.$$
Nếu $\begin{cases} x_1 < m - a \\ x_2 < m - a \end{cases}$ thì $x_1 + x_2 + x_3 < 2m - 2a + x_3$, suy ra $x_3 > m + 2a > m + a$. Do đó, giám khảo $3$ cũng bị loại.
Nếu $\begin{cases} x_1 < m - a \\ x_2 > m + a \end{cases}$ thì do $x_3 \ge x_2 > m + a$ nên giám khảo $3$ cũng bị loại.

- Giả sử giám khảo $2$ và giám khảo $3$ bị loại, khi đó ta có:
$$\text{hoặc là } \begin{cases} x_2 > m + a \\ x_3 > m + a \end{cases} \quad \text{hoặc là } \begin{cases} x_2 < m - a \\ x_3 > m + a \end{cases}.$$
Nếu $\begin{cases} x_2 > m + a \\ x_3 > m + a \end{cases}$ thì $x_1 + x_2 + x_3 > 2m + 2a + x_1$, suy ra $x_1 < m - 2a < m - a$. Do đó, giám khảo $1$ cũng bị loại.
Nếu $\begin{cases} x_2 < m - a \\ x_3 > m + a \end{cases}$ thì do $x_1 \le x_2 < m - a$ nên giám khảo $1$ cũng bị loại.

Tóm lại, trong tình huống 3 này, để có đúng $2$ giám khảo bị loại sau lần tính điểm $TBC$ đầu tiên thì chỉ có một trường hợp duy nhất là giám khảo $1$ và giám khảo $3$ bị loại.

*Thí dụ:* Giám khảo $1$ cho $70$ điểm, giám khảo $2$ cho $80$ điểm, giám khảo $3$ cho $93$ điểm, khi đó điểm $TBC = 81$. Trong trường hợp này, điểm của cả hai giám khảo $1$ và $3$ đều lệch so với điểm $TBC$ quá $\pm 10$ nên bị loại. Điểm cuối cùng của thí sinh sẽ là điểm của giám khảo $2$ ($80$ điểm).

**d) Tình huống 4:** *Cả 3 giám khảo đều bị loại sau lần tính điểm $TBC$ đầu tiên.*

*Thí dụ:* Giám khảo $1$ cho $70$ điểm, giám khảo $2$ cho $71$ điểm, giám khảo $3$ cho $36$ điểm, khi đó điểm $TBC = 59$. Trong trường hợp này, điểm của cả $3$ giám khảo lệch với điểm $TBC$ quá $\pm 10$ nên đều bị loại. Do đó, không có kết quả cuối cùng cho thí sinh.

## 3. Điều kiện của $a$ để thí sinh luôn có kết quả cuối cùng

Trong một cuộc thi, nếu chúng ta cứ lấy điểm $TBC$ của tất cả các giám khảo làm kết quả điểm cho thí sinh mà không cần thêm điều kiện gì thì điểm của thí sinh luôn xác định. Tuy nhiên, nếu phải đưa thêm điều kiện để loại các giám khảo có điểm lớn hơn hoặc nhỏ hơn điểm $TBC$ là $a$ điểm thì như đã phân tích ở trên, có thể xảy ra tình huống là không xác định được điểm cuối cùng cho thí sinh. Do đó, một câu hỏi được đặt ra ở đây là: $a$ phải thỏa mãn điều kiện nào để kết quả điểm cuối cùng của thí sinh luôn tồn tại?

**Đối với trường hợp Ban giám khảo có 2 thành viên.**

- Nếu chọn $a \ge 50$ thì do $0 \le x_1 \le x_2 \le 100$ nên ta luôn có $x_2 - x_1 \le 100 \le 2a$ hay
$$\begin{cases} x_1 \ge \dfrac{x_1 + x_2}{2} - a \\[6pt] x_2 \le \dfrac{x_1 + x_2}{2} + a \end{cases}.$$
Các điều kiện này chứng tỏ không có ai trong Ban giám khảo bị loại cho dù họ có cho điểm bao nhiêu đi chăng nữa trong phạm vi từ $0$ đến $100$. Điểm cuối cùng của thí sinh luôn là $\dfrac{x_1 + x_2}{2}$. Thí dụ, trong trường hợp xấu nhất là một giám khảo cho $100$ điểm và giám khảo còn lại cho $0$ điểm thì thí sinh vẫn có kết quả cuối cùng là $50$ điểm.
- Nếu chọn $a < 50$ thì nguy cơ không xác định được điểm của thí sinh vẫn xảy ra nếu $2$ giám khảo cho điểm như thí dụ vừa nêu.

Tóm lại, trong trường hợp Ban giám khảo có $2$ thành viên và điểm được cho theo thang điểm $100$ thì để kết quả điểm cuối cùng của thí sinh luôn tồn tại, Ban tổ chức chỉ cần chọn điểm lệch $a \ge 50$. Tuy nhiên, trong trường hợp chọn như vậy thì không có ý nghĩa gì (tức là cũng giống như việc không đưa ra điều kiện).

**Đối với trường hợp Ban giám khảo có 3 thành viên.**

- Nếu chọn $a \ge \dfrac{100}{3}$ thì không bao giờ cả $3$ giám khảo đều bị loại sau lần tính điểm $TBC$ đầu tiên. Thật vậy, giả sử cả $3$ giám khảo đều bị loại thì xảy ra $2$ trường hợp, hoặc là
$$\begin{cases} 0 \le x_1 < m - a \\ 0 \le x_2 < m - a \\ m + a < x_3 \le 100 \end{cases} \quad \text{hoặc là } \begin{cases} 0 \le x_1 < m - a \\ m + a < x_2 \le 100 \\ m + a < x_3 \le 100 \end{cases}.$$
  - Nếu $\begin{cases} 0 \le x_1 < m - a \\ 0 \le x_2 < m - a \\ m + a < x_3 \le 100 \end{cases}$ thì $x_1 + x_2 < 2m - 2a$ hay $x_1 + x_2 + x_3 < 2m - 2a + x_3$, suy ra $x_3 > m + 2a > 3a \ge 100$ (vô lý).
  - Nếu $\begin{cases} 0 \le x_1 < m - a \\ m + a < x_2 \le 100 \\ m + a < x_3 \le 100 \end{cases}$ thì $x_2 + x_3 > 2m + 2a \Rightarrow x_1 + x_2 + x_3 > 2m + 2a + x_1 \Rightarrow m > 2a + x_1 \Rightarrow m + a > 3a + x_1$. Mà $m + a < x_3 \le 100$ nên $3a + x_1 < m + a < 100 \Rightarrow x_1 < 100 - 3a \le 0$ (vô lý).

Tóm lại, nếu chọn $a \ge \dfrac{100}{3}$ thì không bao giờ xảy ra tình huống cả $3$ thành viên đều bị loại. Tất nhiên, có thể có đúng $2$ giám khảo bị loại (thí dụ: $x_1 = 25, x_2 = 60$ và $x_3 = 95$ với $a = 34$), hoặc có đúng một giám khảo bị loại (thí dụ: $x_1 = 40, x_2 = 90$ và $x_3 = 95$ với $a = 34$) hoặc không có giám khảo nào bị loại (thí dụ: $x_1 = 33, x_2 = 66$ và $x_3 = 99$ với $a = 34$). Như đã phân tích trong các tình huống của Trường hợp 2 thì khi chọn $a \ge \dfrac{100}{3}$, thí sinh luôn có kết quả cuối cùng của họ.

- Nếu chọn $a < \dfrac{100}{3}$ thì nguy cơ cả $3$ giám khảo bị loại vẫn có thể xảy ra.
  *Thí dụ:* Cho $x_1 = x_2 = 0$ và $x_3 = 100$. Khi đó, điểm $TBC = m = \dfrac{100}{3}$ và ta luôn có:
  $$\begin{cases} x_1 = x_2 = 0 < \dfrac{100}{3} - a < m - a \\[6pt] x_3 = 100 > \dfrac{100}{3} + a > m + a \end{cases}.$$
  Do đó, cả $3$ giám khảo đều bị loại và hiển nhiên không có kết quả cuối cùng cho thí sinh.

Tóm lại, trong trường hợp Ban giám khảo có $3$ thành viên và điểm được cho theo thang điểm $100$ thì để kết quả điểm cuối cùng của thí sinh luôn tồn tại, Ban tổ chức chỉ cần chọn điểm lệch $a \ge \dfrac{100}{3}$. Trong trường hợp này, việc chọn như vậy là có ý nghĩa vì chúng ta có thể loại ra những giám khảo cho điểm quá cao hoặc quá thấp mà thí sinh thì vẫn luôn có kết quả cuối cùng.

**Kết luận.** Trên đây là sự phân tích về một số tình huống cho điểm của các giám khảo trong những cuộc thi mà thành viên của Ban giám khảo là $2$ hoặc $3$. Độc giả có thể nghiên cứu thêm các tình huống đối với những cuộc thi mà Ban giám khảo có từ $4$ thành viên trở lên. Mặt khác, chúng ta cũng có thể đưa ra các bài toán thực tế cụ thể mà để giải được nó, người học cần vận dụng linh hoạt các phương pháp giải hệ phương trình và bất phương trình. Sau đây là một thí dụ minh họa.

**Bài toán:** Trong một cuộc thi hùng biện của học sinh tại một trường học, Ban giám khảo gồm có $5$ thành viên. Ban tổ chức đã đưa ra một điều kiện như sau: Điểm của từng giám khảo được cho từ $0$ điểm đến $100$ điểm. Nếu sau khi tính điểm $TBC$ của các giám khảo, điểm của một giám khảo nào đó lớn hơn hoặc nhỏ hơn điểm $TBC$ $10$ điểm thì điểm của giám khảo đó sẽ bị loại và điểm $TBC$ của thí sinh chỉ được tính đối với những giám khảo còn lại. Sau khi nhận kết quả từ các giám khảo và tiến hành tính toán, Ban thư ký nhận thấy: Trong lần tính thứ nhất, có đúng $1$ giám khảo lớn hơn điểm $TBC$ của cả $5$ giám khảo là $12$ điểm nên điểm của vị giám khảo này đã bị loại ra. Trong lần tính thứ hai, lại có đúng $1$ giám khảo lớn hơn điểm $TBC$ của cả $4$ giám khảo là $12$ điểm nên điểm của vị giám khảo này tiếp tục bị loại ra. Cuối cùng, điểm của $3$ giám khảo còn lại đều bằng nhau.

a) Bạn hãy cho biết điểm cụ thể của từng giám khảo trong cuộc thi này.

b) Cũng hỏi như câu a) nhưng có thêm tình huống: Trong lần tính thứ ba, lại có đúng $1$ giám khảo lớn hơn điểm $TBC$ của cả $3$ giám khảo là $12$ điểm nên điểm của vị giám khảo này tiếp tục bị loại ra. Cuối cùng, điểm của $2$ giám khảo còn lại đều bằng nhau.
