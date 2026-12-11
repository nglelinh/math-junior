---
layout: thtt_article
title: "Về một mô hình toán học của quá trình tự đào tạo"
slug: "06-ve-mot-mo-hinh-toan-hoc-cua-qua-trinh-tu-dao-tao"
section: "Toán học và đời sống"
author: "Trần Đức Chính"
issue: 119
month: "5–6"
year: 1981
magazine_pages: "15–16"
lang: vi
permalink: /thtt/119/06-ve-mot-mo-hinh-toan-hoc-cua-qua-trinh-tu-dao-tao/
---

## I – Mở đầu

Về phương pháp thiết lập một mô hình toán học dự báo hiệu quả quá trình tự đào tạo đã được nhiều tác giả đề cập tới [1, 2, 3]. Trong bài này, chúng tôi xin mở rộng và phát triển kết quả của [1].

Trong [1] phương trình tự học biểu diễn động thái của quá trình mà người học sinh có được thói quen tiếp thu toàn bộ những tác động nhất định của môi trường ngoài. Phương trình này có dạng

$$u_{n+1} = a + m u_n \qquad (1)$$

trong đó $a$ và $m$ là các hằng số $\ge 0$, ($m = 1 - a - b$).

Tác giả thông qua trạng thái cân bằng kiến thức $\widehat{u}$ mà đi đến phương trình mới:

$$\overline{u_{n+1}} = (1 - a - b)\overline{u_n} \qquad (2)$$

Phương trình này có nghiệm:

$$\overline{u_{n+1}} = (1 - a - b)^{n+1} \overline{u_0}, \qquad (3)$$

trong đó $\overline{u_0}$ là khả năng tiếp thu lúc ban đầu.

Tiếp đó, tác giả đã xét các trường hợp cơ bản sau:

1. Nếu $0 < 1 - a - b < 1$ tức là nếu $0 < a + b < 1$ thì $\overline{u_{n+1}} \to 0$ hay $u_{n+1} \to a/(a + b)$.
2. Nếu $a \ne 0$, $b = 0$ thì $u_{n+1} \to 1$.
3. Nếu $a = 0$, $b \ne 0$ thì $u_{n+1} \to 0$.
4. Nếu $a = b \ne 0$ thì $u_{n+1} \to 1/2$.

Ở đây chúng tôi xin mở rộng các kết quả trên bằng cách xét bổ sung một số trường hợp quan trọng khác và tổng quát hóa kết quả của [1].

## II – Một số trường hợp quan trọng khác

Ta nhận xét là phương trình $(1)$ là tuyến tính. Có $2$ trường hợp nữa cần xét mà tác giả của [1] chưa đề cập tới: Đó là các trường hợp:

$$a + b = 0 \quad \text{và} \quad a + b = 1.$$

Trường hợp $a + b = 0$ tức $m = 1$ và $u_{n+1} = a + u_n$. Điều này không thể xảy ra vì khi $a + b = 0$ ta có ngay $a = b = 0$ (do $a \ge 0$, $b \ge 0$) và trạng thái cân bằng $\widehat{u}$ là không xác định (vì $\widehat{u} = a/(a + b)$).

Trường hợp $a + b = 1$ tức $m = 0$ và $u_{n+1} = a$. Dễ thấy rằng khi $a + b = 1$ ta có trạng thái cân bằng kiến thức $\widehat{u}$, bởi vì lúc đó $u_{n+1} \to \widehat{u} = a/(a + b) = a/1 = a$, nghĩa là khả năng tiếp thu kiến thức của người học sinh lúc đó ở trạng thái không đổi (trong suốt cả quá trình học tập). Ta nhận xét thêm rằng khi $m = 0$ (tức $a + b = 1$) thì đường thẳng $u_{n+1} = a + m \cdot u_n = a + 0 \cdot u_n = a$ có vị trí nằm ngang tức là song song với trục hoành và cách trục hoành một khoảng bằng $a$.

Ta nhận thấy hàm tuyến tính đạt cực trị ở hai đầu, nếu nó bị giới nội trong một khoảng xác định cho trước. Ở đây, khoảng xác định của hàm $u_{n+1}$ là $[0, 1]$ còn của biến $u_n$ cũng là $[0, 1]$.

Vậy khi $m = 0$ (tức là sự tiếp thu ở trạng thái cân bằng):

- Nếu $a = 0$ thì $b = 1$ và $u_{n+1} = 0$ ($\min$).
- Nếu $a = 1$ thì $b = 0$ và $u_{n+1} = 1$ ($\max$).
- Nếu $a = b$ thì do $a + b = 1$ nên $a = b = 1/2$ và $u_{n+1} = a = 1/2$. Nghĩa là, ta lại trở về các kết quả của [1].

Ta hãy chứng minh rằng điều kiện $m \ge 0$, $a \ge 0$, $b \ge 0$ là điều kiện cần thiết để suy ra $0 \le a + b \le 1$ (xem [1]). Thực vậy, từ điều kiện $a \ge 0$, $b \ge 0$ ta có $a + b \ge 0$ hay $a + b \ge 1 - 1$ hay $1 \ge 1 - (a + b)$ tức $1 \ge m$ hay $m \le 1$. Mặt khác, vì $m \ge 0$ (theo [1]) hay $1 - (a + b) \ge 0$ hay $a + b \le 1$. Vậy điều kiện $0 \le m \le 1$ tương đương với $0 \le a + b \le 1$. Như vậy điều kiện $0 \le a + b \le 1$ của [1] có thể thay thế bằng điều kiện $0 \le m \le 1$ đầy đủ và chính xác hơn.

Vì hệ số góc $m$ của đường thẳng $u_{n+1} = a + m \cdot u_n$ nằm trong khoảng $[0, 1]$ nên suy ra góc nghiêng của đường thẳng với trục hoành phải thỏa mãn điều kiện:

$$0 \le \alpha \le 45^\circ.$$

Nghĩa là, xét trên quan điểm qui hoạch tuyến tính thì miền xác định của lời giải phương trình tự học là miền bị giới hạn trong phần vạch vạch (xem hình vẽ): Hai cạnh trên và dưới tương ứng với hai trường hợp $a = 1$, $b = 0$ và $a = 0$, $b = 1$; Cạnh nghiêng của tứ giác ứng với trường hợp $m = 1$ ($\operatorname{tg}\alpha = 1$) tức $a + b = 0$; còn cạnh bên đứng ứng với trường hợp $u_{n+1} = u_n = 1$, nghĩa là lúc đó $u_{n+1}$ không phụ thuộc vào $m$ tức là vào $a$ và $b$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/119/figures/fig-06-h1.svg' | relative_url }}" alt="Đồ thị miền xác định của lời giải phương trình tự học u_{n+1} = a + m u_n">
  <figcaption>Miền xác định của phương trình tự học</figcaption>
</figure>

Từ các nhận xét trên, ta có kết luận là đường thẳng $u_{n+1} = a + m \cdot u_n$ luôn đi qua điểm $(0, a)$ và quay xung quanh điểm này trong phạm vi góc $\alpha$ ($0 \le \alpha \le 45^\circ$) tạo thành trạng thái động («động thái») biểu diễn quá trình động mà người học sinh có được thói quen tiếp thu toàn bộ những tác động của môi trường ngoài. Đó là phương trình duy nhất biểu diễn được quá trình tự đào tạo hay là mô hình dự báo duy nhất hiệu quả của quá trình tự đào tạo.

Chúng ta hãy chứng minh rằng: giữa $u_{n+1}$ và $u_n$ không thể có quan hệ hàm mũ.

Thực vậy: giả sử rằng $u_{n+1} = a + m u_n^n$ ($n$ là số tự nhiên). Vì cơ số $0 \le u_n \le 1$ nên khi $n$ tăng ta sẽ có: $m \cdot u_n^n \to 0$, hay nói cách khác khi $n$ tăng, ta nhận thấy: với $a \ge 0$, $m \ge 0$ thì $u_{n+1}$ cứ giảm dần về $a$, nghĩa là sự tiếp thu kiến thức cứ giảm dần, hay nói khác, người học sinh luôn luôn chịu các tác động tiêu cực. Điều đó là không thực tế.

Cuối cùng chúng tôi muốn nhấn mạnh rằng quá trình tự học của người học sinh là quá trình tự điều khiển và có thể điều khiển được [2]. Bằng cách cho hệ số góc $m$ biến thiên ($0 \le m \le 1$) tức là cho đường thẳng $u_{n+1} = a + m \cdot u_n$ quay quanh điểm $(0, a)$ trong phạm vi góc $0 \le \alpha \le 45^\circ$, ta có thể điều khiển cường độ các tác động tích cực và tiêu cực $a$ và $b$ (vì thông qua chúng mà điều khiển $m$, nghĩa là điều khiển đường thẳng quay) để đạt được mục đích là hiệu quả quá trình tự đào tạo là tối đa, nghĩa là $u_{n+1} \to 1$. Một trong các biện pháp đó là cho $m = 0$, và $b = 0$. Có thể dùng biện pháp cho $r = (a/b) \to 9$ hoặc $10$ thì hiệu quả đào tạo sẽ tiến tới $\widehat{u} = a/(a + b) = r/(r + 1) \to 1$ hay $u_{n+1} \to 1$. Nghĩa là ta có kết quả của [1].

## Chú thích

- **[1].** *Phan Đức Thành* — Phương trình tự học. Báo Toán học và tuổi trẻ số 105 tháng 6/1978 *(kỳ 6 năm 1978)*.
- **[2].** *Ngô Văn Thảo, Nguyễn Đức Trung* — Điều khiển việc tự học của học sinh tại chức. Tập san Đại học và Trung học chuyên nghiệp, số 1 năm 1978.
- **[3].** *Trần Đức Chính* — Ứng dụng phương trình tự học để dự báo hiệu quả tự đào tạo của học sinh tại chức. Báo cáo tại hội nghị công đoàn thành phố Hà Nội, năm 1980.
