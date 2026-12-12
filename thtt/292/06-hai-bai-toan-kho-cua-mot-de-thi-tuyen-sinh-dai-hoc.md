---
layout: thtt_article
title: "Hai bài toán khó của một đề thi tuyển sinh đại học & Bài nào khó hơn?"
slug: "06-hai-bai-toan-kho-cua-mot-de-thi-tuyen-sinh-dai-hoc"
section: "Chuẩn bị thi vào đại học"
author: "Trần Tuấn Điệp (GV khoa Toán ĐHBK Hà Nội), Võ Văn Quang (Nghệ An)"
issue: 292
month: "10"
year: 2001
magazine_pages: "8–9"
pages: "8–9"
lang: vi
permalink: /thtt/292/06-hai-bai-toan-kho-cua-mot-de-thi-tuyen-sinh-dai-hoc/
---

Đề thi tuyển sinh Đại học Vinh năm 2001 đã thực sự thách thức năng lực tư duy và kĩ năng vận dụng kiến thức của các thí sinh. Trong tổng số bốn bài lớn gồm $12$ câu hỏi của đề bài, số những câu có thể liệt vào loại khó chiếm tỉ lệ hơn một nửa, chắc rằng không mấy thí sinh hoàn thành được trọn vẹn bài giải. Bài viết này phân tích chi tiết cách giải một số bài khó tiêu biểu.

### Bài 1 (Câu II.3)

*Chứng minh rằng nếu $a, b, c$ là độ dài ba cạnh của một tam giác có chu vi bằng $3$ thì:*
$$3a^2 + 3b^2 + 3c^2 + 4abc \ge 13. \qquad (1)$$

**Giải.** Gọi $T = 3a^2 + 3b^2 + 3c^2 + 4abc$.

**Cách 1.** Do vai trò của $a, b, c$ trong BĐT $(1)$ như nhau nên không giảm tính tổng quát có thể coi $0 \le a \le b \le c$. Từ $a + b + c = 3$ và $a + b > c$ suy ra
$$1 \le c < \frac{3}{2}. \qquad (2)$$
Ta biến đổi:
$$T = 3(a^2 + b^2) + 3c^2 + 4abc = 3\left[(a + b)^2 - 2ab\right] + 3c^2 + 4abc = 3(3 - c)^2 + 3c^2 - 2ab(3 - 2c).$$
Do $3 - 2c > 0$ và để ý $ab \le \left(\dfrac{a + b}{2}\right)^2$ (3), suy ra:
$$\begin{aligned}
T &\ge 3(3 - c)^2 + 3c^2 - \frac{1}{2}(a + b)^2(3 - 2c) \\
&= 3(2c^2 - 6c + 9) - \frac{1}{2}(3 - c)^2(3 - 2c) \\
&= c^3 - \frac{3}{2}c^2 + \frac{27}{2} = f(c) \quad \text{với mọi } c \text{ thỏa mãn } (2).
\end{aligned}$$
Ta có $f'(c) = 3c^2 - 3c = 3c(c - 1) \ge 0$. Suy ra hàm số $f(c)$ đồng biến trên khoảng $\left[1; \dfrac{3}{2}\right)$, vì vậy:
$$T \ge f(c) \ge f(1) = 1 - \frac{3}{2} + \frac{27}{2} = 13$$
đồng thời $T = 13$ khi và chỉ khi $c = 1$. Với giả thiết $a \le b \le c$, $a + b + c = 3$ và $(3)$ suy ra $a = b = c = 1$, tức là tam giác đều.

*Phân tích:* Chỗ khó của đề bài là sự hiện diện của số hạng $4abc$ ở vế trái của BĐT $(1)$. Việc áp dụng các BĐT cơ bản quen thuộc như Côsi hoặc Bunhiacôpxki trực tiếp tỏ ra không thích hợp. Bằng cách sắp thứ tự $a \le b \le c$ và ước lượng $T$ bởi một hàm số chỉ phụ thuộc biến $c$ ta sẽ đạt được mục đích!

**Cách 2.** Trước hết ta chứng minh rằng nếu $a, b, c$ là ba số dương thì có:
$$abc \ge (a + b - c)(b + c - a)(c + a - b). \qquad (4)$$
*Thật vậy,* từ $a^2 \ge a^2 - (b - c)^2 = (a + b - c)(a + c - b)$ và hai bất đẳng thức tương tự, nhân lại suy ra $a^2 b^2 c^2 \ge (a + b - c)^2(b + c - a)^2(c + a - b)^2$, nên $abc \ge (a + b - c)(b + c - a)(c + a - b)$.

Viết $(4)$ dưới dạng $abc \ge (a + b + c - 2c)(b + c + a - 2a)(c + a + b - 2b)$ và thay $a + b + c = 3$:
$$abc \ge (3 - 2c)(3 - 2a)(3 - 2b) = 27 - 18(a + b + c) + 12(ab + bc + ca) - 8abc = -27 + 12(ab + bc + ca) - 8abc.$$
Suy ra $3abc \ge -9 + 4(ab + bc + ca)$. Từ đó:
$$\begin{aligned}
T &\ge 3(a^2 + b^2 + c^2) - 12 + \frac{16}{3}(ab + bc + ca) \\
&= 3(a + b + c)^2 - 6(ab + bc + ca) - 12 + \frac{16}{3}(ab + bc + ca) \\
&= 27 - 12 - \frac{2}{3}(ab + bc + ca) \ge 15 - \frac{2}{9}(a + b + c)^2 = 15 - 2 = 13 \quad (\text{đpcm}).
\end{aligned}$$

*Phân tích:* Nhờ $(4)$ ta ước lượng được $T$ mà không cần sắp thứ tự $a \le b \le c$; hơn nữa có thể giảm giả thiết $a, b, c$ là ba cạnh tam giác xuống $a, b, c > 0$ và $a + b + c = 3$.

### Bài 2 (Câu IV.1, IV.2)

1) Tính tích phân $I = \displaystyle\int_0^{\pi/2} \ln\frac{(1 + \sin x)^{1 + \cos x}}{1 + \cos x}\,dx$.
2) Tính tích phân $J = \displaystyle\int_{-\pi/3}^{\pi/3} \frac{x\sin x}{\cos^2 x}\,dx$.

**Giải.**

1) Dễ thấy $I = I_1 - I_2$ trong đó $I_1 = \displaystyle\int_0^{\pi/2} (1 + \cos x)\ln(1 + \sin x)\,dx$ và $I_2 = \displaystyle\int_0^{\pi/2} \ln(1 + \cos x)\,dx$.

Trong tích phân $I_1$, đổi biến $x = \dfrac{\pi}{2} - t$ ta có:
$$\begin{aligned}
I_1 &= -\int_{\pi/2}^0 (1 + \sin t)\ln(1 + \cos t)\,dt = \int_0^{\pi/2} \ln(1 + \cos t)\,dt + \int_0^{\pi/2} \ln(1 + \cos t)\sin t\,dt \\
&= I_2 - \int_0^{\pi/2} \ln(1 + \cos t)\,d(1 + \cos t).
\end{aligned}$$
Đổi biến $1 + \cos t = z$ ta được:
$$I = I_1 - I_2 = -\int_2^1 \ln z\,dz = \int_1^2 \ln z\,dz = \left. z\ln z \right|_1^2 - \int_1^2 \frac{dz}{z} \cdot z = 2\ln 2 - 1 = \ln\frac{4}{e}.$$

*Phân tích:* Phép đổi biến $x = \dfrac{\pi}{2} - t$ giúp biểu diễn $I_1$ theo $I_2$ là nét đặc trưng trong kĩ thuật tính tích phân xác định; nếu cố tìm nguyên hàm sẽ lâm vào ngõ cụt.

2) Để tính $J$, do hàm dưới dấu tích phân là hàm chẵn ta viết $J = 2\displaystyle\int_0^{\pi/3} x\,d\left(\frac{1}{\cos x}\right)$, rồi áp dụng công thức tích phân từng phần với lưu ý:
$$\int_0^{\pi/3} \frac{dx}{\cos x} = \left.\ln\left|\tan\left(\frac{x}{2} + \frac{\pi}{4}\right)\right|\right|_0^{\pi/3} = \ln\tan\frac{5\pi}{12}$$
sẽ thu được kết quả $J = \dfrac{4\pi}{3} - 2\ln\tan\dfrac{5\pi}{12}$.

## Ý kiến bạn đọc: Bài nào khó hơn?

Bạn hãy so sánh hai bài toán:

- **Bài 1.** Cho $3$ số dương $a, b, c$ thỏa mãn điều kiện $abc = 1$. Hãy tìm giá trị nhỏ nhất của biểu thức:
$$P = \frac{bc}{a^2 b + a^2 c} + \frac{ca}{b^2 c + b^2 a} + \frac{ab}{c^2 a + c^2 b}.$$
- **Bài 2.** Cho $a, b, c$ là $3$ số dương thỏa mãn $abc = 1$. Chứng minh rằng:
$$\frac{1}{a^3(b + c)} + \frac{1}{b^3(c + a)} + \frac{1}{c^3(a + b)} \ge \frac{3}{2}.$$

(Xem cách giải bài 2 và bài 1 ở THTT số 248 (2/1998)). Bài 1 là đề thi tuyển sinh vào Đại học Nông nghiệp I Hà Nội năm 2000 còn bài 2 là đề thi toán quốc tế lần thứ 36 (1995). Bài 1 có khi còn khó hơn bài 2, thế mà học sinh dự thi đại học phải giải quyết trong thời gian ngắn còn bài 2 được giải trong thời gian dài (IMO 36). Các bạn có ý kiến gì về sự kiện trên?

*— Võ Văn Quang (Đội 6, xã Hưng Xá, Hưng Nguyên, Nghệ An)*
