---
layout: thtt_article
title: "Thi giải toán trên máy tính bỏ túi"
slug: "08-thi-giai-toan-tren-may-tinh-bo-tui"
section: "Các kì thi toán"
author: "Tạ Duy Phượng (Viện Toán học)"
issue: 299
month: "05"
year: 2002
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/299/08-thi-giai-toan-tren-may-tinh-bo-tui/
---

Ngày 25.3.2001, Vụ Trung học Phổ thông đã tổ chức kì thi khu vực "Giải toán trên máy tính điện tử bỏ túi" lần thứ hai. 38 tỉnh, thành phố đã cử đội tuyển tham dự tại một trong 4 địa điểm: Phú Thọ, Hải Phòng, Đà Nẵng và Tây Ninh. Mỗi đội đầy đủ gồm 5 học sinh THPT và 5 học sinh THCS. Các tỉnh có nhiều thí sinh đoạt giải là Bắc Ninh (10/10); Phú Thọ, Hải Phòng, Nam Định, Vĩnh Phúc, Tp. HCM (9/10). Với sự tài trợ của Công ty xuất nhập khẩu Bình Tây, tất cả thí sinh đều được quà lưu niệm, 50% số thí sinh mỗi cấp của từng khu vực được trao giải (nhất: 800.000 đồng, nhì: 500.000 đồng, ba: 200.000 đồng, khuyến khích 150.000 đồng).

Bài viết này giới thiệu một số bài trong hai đề dự bị của Phổ thông Trung học cơ sở để bạn đọc tham khảo.

**Bài 1.** *Cho $u_1 = 1$; $u_2 = 2$ và $u_{n+1} = 3u_n + u_{n-1}$ với mọi $n \ge 2$. Lập quy trình tính $u_n$ trên máy Casio fx-220 và tính $u_{18}; u_{19}; u_{20}$.*

**Giải:** Khai báo: `2` `[Min]` `×` `3` `+` `1` `=`

Và lặp lại: `[SHIFT]` `[X↔M]` `+` `[MR]` `×` `3` `=`

Kết quả: $u_{18} = 1396700389$; $u_{19} = 4612988018$; $u_{20} = 1523566443$. *(Lưu ý: giá trị đúng $u_{20} = 3u_{19} + u_{18} = 15235664443$.)*

*Lời bình:* Dãy $u_1 = a$; $u_2 = b$ và $u_{n+1} = \alpha u_n + \beta u_{n-1}$ với mọi $n \ge 2$ là suy rộng của dãy Phi-bô-na-xi (Fibonacci): $u_1 = 1$; $u_2 = 1$; $u_{n+1} = u_n + u_{n-1}$ (xem quy trình tính $u_n$ trên TH&TT số 6/1993 và 4/1994) và dãy Luy-ca (Lucas): $u_1 = a$; $u_2 = b$; $u_{n+1} = u_n + u_{n-1}$ (Thi khu vực năm 2001).

**Bài 2.** *Cho $u_1 = 1$; $u_2 = 1$ và $u_{n+1} = u_n^2 + u_{n-1}^2$ với mọi $n \ge 2$. Lập quy trình tính $u_n$ và quy trình tính phần dư của $u_n$ khi chia cho $7$. Hỏi $u_{2002}$ có chia hết cho $7$ không.*

**Bài 3.** *Tìm hai chữ số cuối cùng của số: $2^{1999} + 2^{2000} + 2^{2001}$.*

**Giải:** Ta có:
$$2^{1999} + 2^{2000} + 2^{2001} = 2^{1999}(1 + 2 + 2^2) = 7 \times 2^9 \times 2^{10} \times 2^{1980} = 7 \times 2^9 \times 2^{10} \times (2^{20})^{99}.$$

Vì *(dùng máy)*: $2^9 = 512$; $2^{10} = 1024$; $2^{20} = (2^{10})^2 = 1048576$ và số có hai chữ số tận cùng là $76$ lũy thừa bậc bất kỳ vẫn có hai chữ số tận cùng là $76$ *(dùng máy kiểm tra)* nên $(2^{20})^{99}$ cũng có hai chữ số tận cùng là $76$.

Do đó:
$$2^{1999} + 2^{2000} + 2^{2001} = 7 \times 2^9 \times 2^{10} \times (2^{20})^{99} = 7 \times 512 \times 1024 \times (\ldots 76) = \ldots 16.$$

Vậy hai chữ số cuối cùng của số $2^{1999} + 2^{2000} + 2^{2001}$ là $16$.

**Bài 4.**
a) *Tìm số tự nhiên nhỏ nhất mà bình phương của nó là một số bắt đầu bằng chữ số $19$ và kết thúc bằng chữ số $89$.*
b) *Tìm tất cả các số tự nhiên $n$ sao cho $n^2$ là một số gồm $12$ chữ số có dạng: $n^2 = \overline{2525******89}$ (trong đó sáu dấu $*$ biểu thị sáu chữ số, có thể khác nhau).*

**Giải:**
a) Để $a^2$ là một số bắt đầu bằng chữ số $19$ thì nó phải có dạng:
$$19 \times 10^n \le a^2 < 20 \times 10^n \quad \text{hay} \quad 19 \le a^2 \times 10^{-n} < 20.$$
- Nếu $n = 2k$ thì *(dùng máy)*: $4{,}3588989 \approx \sqrt{19} \le a \times 10^{-k} < \sqrt{20} \approx 4{,}4721359$.
- Nếu $n = 2k + 1$ thì *(dùng máy)*: $13{,}78404875 \approx \sqrt{190} \le a \times 10^{-k} < \sqrt{200} \approx 14{,}14213562$.

Cho $k = 0; 1; 2$ ta được: $a = 14; 44; 138; 139; 140; 141; 436; \ldots; 447; 1379; 1380; \ldots; 1414$.

Vì $a^2$ có tận cùng là $9$ nên $a$ chỉ có thể có tận cùng là $3$ hoặc $7$. Thử trên máy các số: $13; 23; \ldots; 83; 93; 17; 27; \ldots; 87; 97$ ta tìm được: để $a^2$ có tận cùng là $89$ thì $a$ phải có hai số tận cùng là một trong các số sau: $17; 33; 67; 83$.

Vậy trong các số $a$ có tận cùng là $17; 33; 67; 83$ và $a^2$ là một số bắt đầu bằng chữ số $19$ thì số bé nhất phải tìm là: $1383$. Thử lại *(dùng máy)*: $1383^2 = 1912689$.

b) Ta có: $2525 \times 10^8 \le x^2 < 2526 \times 10^8$. Nghĩa là:
$$50{,}24937811 \times 10^4 \approx \sqrt{2525} \times 10^4 \le x < \sqrt{2526} \times 10^4 \approx 50{,}25932749 \times 10^4.$$
Vậy $502493 < x < 502593$. Theo câu a) thì số cần tìm có tận cùng là: $17; 33; 67; 83$. Suy ra các số cần tìm là: $502517; 502533; 502567; 502583$.

**Bài 5.** *Tìm số tự nhiên $n$ ($1000 \le n \le 2000$) để $a_n = \sqrt{57121 + 35n}$ cũng là số tự nhiên.*

**Giải:** Vì $1000 \le n \le 2000$ nên *(dùng máy)*:
$$303{,}51441 \approx \sqrt{57121 + 35 \times 1000} \le a_n = \sqrt{57121 + 35n} \le \sqrt{57121 + 35 \times 2000} \approx 356{,}54032.$$
Suy ra: $304 \le a_n \le 356$.

Vì $a_n^2 = 57121 + 35n$ nên $a_n^2 - 1 = 35(1632 + n)$ phải chia hết cho $35 = 5 \times 7$. Chứng tỏ hoặc $a_n + 1$ hoặc $a_n - 1$ phải chia hết cho $7$, hay $a_n = 7k - 1$ hoặc $a_n = 7k + 1$.

- Nếu $a_n = 7k + 1$ thì $304 \le a_n = 7k + 1 \le 356$ hay $44 \le k \le 50$. Vì $a_n^2 - 1$ chia hết cho $5$ nên $k = 44; 45; 49; 50$. Từ đó ta được 4 số:
  - $k = 44, a_n = 309, n = 1096$;
  - $k = 45, a_n = 316, n = 1221$;
  - $k = 49, a_n = 344, n = 1749$;
  - $k = 50, a_n = 351, n = 1888$.
- Tương tự, nếu $a_n = 7k - 1$ thì ta được thêm 4 số:
  - $k = 45, a_n = 314, n = 1185$;
  - $k = 46, a_n = 321, n = 1312$;
  - $k = 50, a_n = 349, n = 1848$;
  - $k = 51, a_n = 356, n = 1889$. *(Lưu ý: với $a_n = 356$ thì $n = (356^2 - 57121)/35 = 1989$.)*

**Bài 6.** *Tìm số tự nhiên $n$ nhỏ nhất sao cho $n^3$ là một số có ba chữ số đầu và bốn chữ số cuối đều bằng $1$.*

**Giải:** Để $n^3$ có tận cùng là $11$ thì $n$ có đuôi là $1$. *Thử trên máy* các số $11, 21, 31, 41, 51, 61, 71, 81, 91$ được duy nhất $71$ khi lũy thừa bậc ba được số có tận cùng là $11$. Tương tự, *(thử trên máy)* để $n^3$ có tận cùng là $111$ thì $n$ phải có tận cùng là: $471$ và để $n^3$ có tận cùng là $1111$ thì $n$ phải có tận cùng là: $8471$.

Giả sử $m$ là số chữ số đứng giữa các số $111$ và $1111$. Nếu $m = 3k, k \ge 0$ thì $111 \times 10^{3k+4} < n^3 = 111\ldots 1111 < 112 \times 10^{3k+4}$. Suy ra *(tính trên máy)*:
$$10{,}35398805 \times 10^{k+1} \approx \sqrt[3]{1110} \times 10^{k+1} < n < \sqrt[3]{1120} \times 10^{k+1} \approx 10{,}3849882 \times 10^{k+1}.$$

Do đó $k \ge 1$. Cho $k = 1$ ta được: $n$ bắt đầu bằng số $103$, nghĩa là $n = 103\ldots 8471$. Số nhỏ nhất trong các số đó là: $n = 1038471$.

Khi $m = 3k + 1$ và $m = 3k + 2, k \ge 0$ ta được các số dạng này đều vượt quá số $1038471$.

Vậy số nhỏ nhất trong các số đó là: $n = 1038471$; $n^3 = 1\,119\,909\,991\,289\,361\,111$.

*Chú ý: Không thể dùng máy tính trực tiếp số $n^3 = 1038471^3 = 1{,}119909991 \times 10^{18}$ vì tràn màn hình. Ta phải kết hợp giữa tính trên máy và trên giấy như sau:*
$$\begin{aligned}
1038471^3 &= (1038 \times 10^3 + 471)^3 \\
&= 1038^3 \times 10^9 + 3 \times 1038^2 \times 10^6 \times 471 + 3 \times 1038 \times 10^3 \times 471^2 + 471^3 \\
&= 1118386872000000000 + 1522428372000000 + 690812874000 + 104487111 \\
&= 1119909991289361111.
\end{aligned}$$

*(Kì sau đăng tiếp)*

---

**Đón đọc THTT SỐ 300 (6/2002):**
- Đề thi vào lớp 10 chuyên trường THPT năng khiếu ĐHQG Tp. Hồ Chí Minh năm 2001.
- Một số hệ thức liên hệ giữa đường thẳng và đường tròn.
- Ứng dụng tính đối xứng của hàm bậc 4 vào giải toán.
- Ý kiến bạn đọc về sự tiếp xúc của hai đồ thị hàm số.
- Thi giải toán bằng máy tính bỏ túi (đăng tiếp).
- Các bài đố vui trong Câu lạc bộ, Giải trí, Toán học muôn màu...
