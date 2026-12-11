---
layout: thtt_article
title: "Về các số nguyên tố"
slug: "05-ve-cac-so-nguyen-to"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Ngô Duy Ninh"
issue: 126
month: "7–8"
year: 1982
magazine_pages: "13–15"
lang: vi
permalink: /thtt/126/05-ve-cac-so-nguyen-to/
---

Các số nguyên tố là vấn đề trung tâm, và là cửa ngõ để bước vào lâu đài số học. Chẳng những như thế, mà nó còn ảnh hưởng sâu sắc đến cả các ngành toán học khác. Vì vậy nó đã thu hút sức lực của rất nhiều nhà toán học của mọi thế kỷ.

Cách đây 2200 năm, người Hy Lạp đã chứng minh rằng: số các số nguyên tố là vô hạn. Tuy nhiên, người ta muốn có một công thức để viết ra một số nguyên tố lớn tùy ý. Nhưng việc tìm kiếm một công thức như vậy chẳng mang lại một kết quả gì hơn việc đi tìm hòn đá thần kỳ để biến mọi kim loại thành vàng, hoặc một công thức toàn năng và toàn mỹ để giải mọi bài toán: «có những ước mơ lớn lao vẫn chỉ là mơ ước mà thôi».

Tuy không tìm ra một công thức có ích như vậy, song người ta có thể biểu diễn khá đẹp một số nguyên tố theo mọi số nguyên tố.

**ĐỊNH LÝ SIERPINSKI:** Gọi $p_n$ là số nguyên tố thứ $n$, và

$$\alpha = \sum_{n=1}^{\infty} p_n 10^{-2^n}$$

thì

$$p_n = \left[10^{2^n} \alpha\right] - 10^{2^{n-1}} \left[10^{2^{n-1}} \cdot \alpha\right].$$

Người ta nghĩ rằng có thể tìm được mọi số nguyên tố từ các số tự nhiên bằng cách gạn lọc, và phương pháp đầu tiên ra đời là cái «sàng» của Eratosthène — nhà bác học cổ Hy Lạp, đưa ra từ thế kỷ 3 trước công nguyên. Về sau này là một loạt các «sàng» cải tiến từ «sàng» Eratosthène. Ngoài ra, cũng có một số định lý để nghiệm biết một số nguyên tố hay không; chẳng hạn định lý Wilson, và

**ĐỊNH LÝ LUCAS:** Một số $p$ là nguyên tố khi và chỉ khi tồn tại số nguyên $a$ để $a^{p-1} - 1 \;\vdots\; p$ và với mọi số $n$ là ước của $p - 1$, $n < p - 1$ thì $a^n - 1$ không chia hết cho $p$.

Việc áp dụng định lý Lucas để tìm một số nguyên tố là không thực tế vì nó còn lâu hơn cách dùng «sàng» của Eratosthène.

Dù không đạt được điều mong muốn, các nhà toán học vẫn không nản chí. Họ khảo sát bài toán theo khía cạnh khác và tìm cách giảm nhẹ các yêu cầu bằng cách xét các khoảng cách giữa hai số nguyên tố liên tiếp $p_{n+1} - p_n$. Dễ thấy chỉ có $p_1 = 2,\ p_2 = 3$ là hai số nguyên liên tiếp, còn lại: $p_{n+1} - p_n \ge 2$.

Đầu tiên người ta xét các số nguyên tố liên tiếp có khoảng cách bằng $2$ và gọi là cặp số nguyên tố sinh đôi, chẳng hạn, cặp $3, 5$; $5, 7$; $10016957, 10016959$; hoặc: $1\,000\,000\,009\,649,\ 1\,000\,000\,009\,651$.

Có một điều kiện cần và đủ để cho biết các số nguyên tố sinh đôi nhưng thực tế không áp dụng được:

**MỆNH ĐỀ 1:** Điều kiện cần và đủ để một số lẻ $n$ với $n$ và $n + 2$ đều là số nguyên tố là $(n - 1)!$ không chia hết cho $n$ và $n + 2$.

Trong các tài liệu khoảng 20 năm gần đây, các nhà toán học lại nghiên cứu về các bộ bốn số nguyên tố liên tiếp gần nhau nhất, gọi là bộ sinh bốn, có nghĩa là các số nguyên tố có dạng:

$$p_k = n - 4,\quad p_{k+1} = n - 2,\quad p_{k+2} = n + 2,\quad p_{k+3} = n + 4.$$

Hai cấp số cộng thưa nhất (có công sai lớn nhất) chứa tất cả các cặp số nguyên tố sinh đôi (trừ $3$ và $5$) là $6n + 5$ và $6n + 7$. Tương tự 4 cấp số cộng thưa nhất chứa các bộ sinh bốn (trừ $5, 7, 11, 13$) là $30n + 11$, $30n + 13$, $30n + 17$, $30n + 19$.

Từ các biểu thức này suy ra, tất cả các bộ sinh bốn đầu tiên cho đến $10\,000$ (trừ $5, 7, 11, 13$) là khi cho $n = 0, 3, 6, 27, 49, 108, 187, 314$. Và cũng suy ra các chữ số cuối cùng của bộ sinh bốn là $1, 3, 7, 9$. Năm 1959, V. A. Goluber đã tính trong 10 triệu số tự nhiên đầu tiên có $899$ bộ sinh bốn và 15 triệu số đầu tiên có $1209$ bộ sinh bốn. Bộ sinh bốn lớn nhất tính đến năm 1965 là bộ với số nguyên tố nhỏ nhất $2\,863\,308\,731$, do Ferier chỉ ra.

Mặc dù dường như việc chứng minh rằng: tập hợp số nguyên tố sinh đôi cũng như sinh bốn đều vô hạn là đơn giản, mà cũng không ai làm nổi, điều này chứng tỏ ý thức tò mò của con người có thể dễ dàng đưa đến một giả định toán học đơn giản một cách kỳ lạ, mà tính đúng hoặc sai của nó lại thật khó chứng minh!

Cứ mỗi lần gặp khó khăn ta nên suy nghĩ để đổi hướng đi cho hợp lý, và các nhà toán học đã làm như vậy. Thay vì khảo sát các khoảng cách của hai số nguyên tố liên tiếp, họ lại nghiên cứu về sự phân bố của số nguyên tố trên các đoạn số tự nhiên để cho nó chứa ít nhất một số nguyên tố. Nhà toán học Pháp J. L. F. Bertrand đã phát biểu một định đề nhưng không chứng minh (nó liên quan đến một định lý của ông trong lý thuyết nhóm các phép thế).

**ĐỊNH ĐỀ BERTRAND (Thường gọi: bất đẳng thức Tchebychev):** Với $n > 3$, giữa $n$ và $2n - 2$ luôn tồn tại một số nguyên tố.

Năm 1852 định đề này được nhà toán học Nga P. L. Tchebychev chứng minh.

Ngoài ra cũng đã đạt được một số kết quả:

**MỆNH ĐỀ 2:** Với mọi $\varepsilon > 0$ cho trước tùy ý, luôn tồn tại số tự nhiên $n_0$ sao cho với mọi $n > n_0$ để giữa $n$ và $n(1 + \varepsilon)$ có ít nhất một số nguyên tố.

**MỆNH ĐỀ 3:** Giữa $n^2$ và $(n + 1)^2$ luôn có hai số nguyên tố.

Gắn với bài toán trên là bài toán ước lượng số nguyên tố thứ $n$, $p_n$ theo $n$. Dựa vào cách chứng minh tính vô hạn của tập hợp số nguyên tố ta suy ra: $p_n < 2^{2^{n-1}}$. Cố gắng hơn ta có thể chứng minh $p_n < 2^{(n+4)/2}$ hay hơn chút nữa $p_n < 2^{(n+8)/3}$, và xa hơn: $p_n < 2^{(n+24)/6}$ với mọi $n \ge 1$. Nhưng các kết quả này còn quá thô sơ, bởi vì: chẳng hạn với $n = 48$ ta có $p_{48} = 223$, trong khi đó số nguyên tố không vượt quá $2^{(48+24)/6} = 2048$ là $p_{279} = 2039$ (!).

Tuy nhiên, ta cũng tìm được một công thức ước giá mạnh hơn, theo các số nguyên tố còn lại:

$$p_n < e \prod_{i=1}^{n-1} p_i^{1/(p_i - 1)}$$

với mọi $n \ge 2$. Trong đó $e$ là số siêu việt, $e = 2{,}718281\dots$

Mặc dù không tìm được công thức đơn giản để cho biết một số nguyên tố, các nhà toán học lại mơ ước đến một dãy số vô hạn gồm toàn các số nguyên tố. Hai mươi năm trước đây người ta cứ ngỡ rằng ước mơ đó đã thành sự thật (!) bởi vì đã chứng minh được:

**ĐỊNH LÝ 1:** Có một số thực $A$ (vô tỉ) sao cho $[A^{3^n}]$ lấy các giá trị nguyên tố với mọi số tự nhiên $n$.

**ĐỊNH LÝ 2:** Tồn tại số thực $\alpha = \alpha_0$ sao cho các số $[2^{\alpha_0}], [2^{\alpha_1}], \dots$ xác định bởi công thức truy toán: $\alpha_{m+1} = 2^{\alpha_m}$, $m = 0, 1, \dots$ đều là số nguyên tố.

Nhưng hai định lý này chỉ chứng tỏ ước mơ của ta là có cơ sở khoa học, nhưng lại không chỉ ra một dãy số như thế, và mãi đến nay việc xác định các số thực $A$ và $\alpha_0$ vẫn không có gì hy vọng.

Tuy đã giảm nhẹ yêu cầu, nhưng kết quả thu được chẳng có gì đặc sắc, người ta tiếp tục giảm nhẹ hơn nữa yêu cầu, chỉ nghiên cứu về sự phân bố các số nguyên tố trong dãy số tự nhiên.

Ferma (1601–1665) đã phát biểu rằng: các số $F_n = 2^{2^n} + 1$ đều là số nguyên tố, nhưng điều này chỉ đúng với 5 số đầu tiên ứng với $0 \le n \le 4$. Đến năm 1732, Leonhard Euler (1707–1783) đã chứng minh rằng $F_n$ chỉ có ước số dạng $k \cdot 2^{n+2} + 1$ với $k$ là số tự nhiên, trên cơ sở đó ông tìm được nghiệm tự nhiên của phương trình: $2^{2^5} + 1 = (a \cdot 2^7 + 1)(b \cdot 2^7 + 1)$ là: $a = 5,\ b = 52347$; tức là số Ferma thứ 6: $F_5$ là hợp số, và sau này người ta cũng chứng minh được $F_6 = 2^{2^6} + 1 \;\vdots\; 1071 \cdot 2^8 + 1 = 274177$, $F_{1945} \;\vdots\; 5 \cdot 2^{1947} + 1$ và một số các số Ferma hợp số khác.

Đặc biệt, các số Ferma lại góp phần quyết định vào cuộc đời của ông hoàng toán học Gauss, khi ông còn là một thanh niên đang lưỡng lự giữa hai con đường, hiến dâng tài năng xuất sắc của mình cho toán học hay ngôn ngữ học. Đó là phát minh về cách dựng các đa giác đều bằng compa và thước kẻ có liên quan chặt chẽ đến số nguyên tố Ferma. Công trình hoàn thành ngày 30 tháng 3 năm 1796 và công bố ngày 1 tháng 6 năm ấy, khi ông vừa tròn mười tám tuổi (!).

Tập hợp số Ferma hợp số là hữu hạn hay vô hạn đến nay vẫn chưa được giải quyết, mặc dầu đã có nhiều dãy tương tự được chứng minh, chẳng hạn: Với mọi số tự nhiên $k \ne 1$, tồn tại vô số số tự nhiên $n$ để $2^{2^n} + k$ là hợp số, hoặc tồn tại vô số số lẻ $k \ne 1$ để $2^{2^n} + k$ đều là hợp số với mọi $n \ge 1$.

Ngoài ra còn có một kết quả hay sau đây:

**ĐỊNH LÝ ERDŐS PÁL:** Có vô số số tự nhiên $k$ sao cho các số $2^n + k$ ($n \ge 1$) đều là hợp số.

Năm 1644, Mersenne lại nghiên cứu các số dạng: $M_n = 2^n - 1$ (sau này gọi là số Mersenne). Về phần này xin xem bài báo «Số nguyên tố Mecxenno» của Phan Đức Chính (Báo THTT số 1 năm 1982). Ở đây xin nói thêm một cách tìm số Mersenne hợp số, và các phát minh của nhà toán học xuất sắc Euler:

**MỆNH ĐỀ 4:** Nếu số Mersenne $M_p = 2^p - 1$ là số nguyên tố thì $3^{2^{p-1}} + 1$ chia hết cho $M_p$.

Năm 1750, khi nghiên cứu sự phân hoạch của các số, Euler đã đưa ra đồng nhất thức (sau này mang tên ông):

$$\prod_{n=1}^{\infty} (1 - x^n) = \sum_{k=-\infty}^{\infty} (-1)^k x^{(3k^2 - k)/2}.$$

Từ đây Euler đã rút ra một định luật kỳ lạ nhất thuộc về tổng các ước số của nó.

**ĐỊNH LÝ EULER:** Nếu gọi $\sigma(n)$ là tổng các ước số của $n$, thì:

$$\sigma(n) = \sigma(n - 1) + \sigma(n - 2) - \sigma(n - 5) - \sigma(n - 7) + \sigma(n - 12) + \sigma(n - 15) - \dots$$

cứ tiếp tục như vậy chừng nào mà số dưới dấu $\sigma$ còn là số không âm, tuy nhiên nếu có xuất hiện số hạng $\sigma(0)$ thì ta thay nó bằng $n$.

Trong đó dãy số các hiệu cho $n$ là $1, 2, 5, 7, 12, 15, 22, 26, \dots$ chính là các số mũ theo thứ tự tăng dần của chuỗi

$$\sum_{k=-\infty}^{\infty} (-1)^k x^{(3k^2 - k)/2}$$

và dấu cộng trừ xen kẽ nhau: hai dấu cộng rồi hai dấu trừ...

Định lý Euler đặc sắc về mấy phương diện và đến bây giờ vẫn còn có giá trị toán học to lớn. Đặc biệt, từ đó Euler đã chứng minh được số $M_{31} = 2^{31} - 1$ là nguyên tố, đây là số nguyên tố lớn nhất thời đó.

Sau này người ta tìm được một công thức tổng quát hơn công thức Euler: Với số $k$ cho trước, đặt:

$$\prod_{n=1}^{\infty} (1 - x^n)^k = 1 - \sum_{n=1}^{\infty} a_n x^n$$

thì với mọi $n \ge 1$ ta có:

$$\sigma(n) = \sum_{m=1}^{n-1} a_m \sigma(n - m) + \frac{n a_n}{k}.$$

Đến năm 1883, Viện Hàn lâm khoa học Petersbourg đã nhận được bài báo «số $2^{61} - 1 = 2\,305\,843\,009\,213\,693\,951$ là số nguyên tố» mà tác giả là nhà toán học tự học lỗi lạc người Nga: Pervusin. Đáng tiếc là chúng ta biết rất ít về công việc mà Pervusin đã thực hiện ở một tỉnh nông nghiệp hẻo lánh xa các trung tâm văn hóa để chứng minh số $M_{61}$ là nguyên tố.

Viện Hàn lâm đã từ chối việc công bố số Pervusin vì viện sĩ V. Ya. Bunyakovskii không chịu trách nhiệm đảm bảo không có sai sót trong khi giới thiệu số Pervusin. Mãi đến năm 1887, sau khi Zeelkhov cũng chứng minh $M_{61}$ là số nguyên tố, thì mới có quyết định công bố công trình của Pervusin để bảo đảm quyền ưu tiên cho ông.

Về tính vô hạn của các số nguyên tố Mersenne đến nay vẫn chưa được giải quyết, tuy nhiên ta có một mệnh đề đơn giản:

**MỆNH ĐỀ 5:** Hai điều khẳng định sau đây là tương đương:

- Có hữu hạn số $n$ và $n + 1$ có một ước số nguyên tố (mỗi số chỉ có một ước nguyên tố).
- Số nguyên tố Mersenne và số nguyên tố Ferma là hữu hạn.

Nói chung, những số dạng đặc biệt như số Ferma và số Mersenne rất thuận tiện cho việc thử trên máy tính vì nhờ dạng cực kỳ đơn giản khi viết trong hệ đếm nhị phân. Tuy vậy, việc kiểm nghiệm các số này có là hợp số hay không cũng không phải là đơn giản. Chẳng hạn, năm 1957 máy tính điện tử ở Thụy Điển phải mất $5{,}5$ giờ mới chứng minh được số $M_{3217}$ là nguyên tố và $109$ giờ để chứng minh số $M_{M_{13}}$ là hợp số, tuy vậy vẫn không tìm ra một ước số nào của nó; cũng như chưa tìm ra một ước số nào của các số Mersenne nhỏ hơn nhiều, dù rằng người ta đã biết từ lâu nó là hợp số, chẳng hạn: $M_{101} = 2^{101} - 1$ có $31$ chữ số và $M_{257} = 2^{257} - 1$ có $77$ chữ số.

Nhân đây cũng xin nêu ra một mệnh đề có liên quan đến sự biểu diễn các số nguyên tố trong hệ đếm nhị phân, được phát minh ra khi nghiên cứu các số nguyên tố bằng máy tính điện tử.

**MỆNH ĐỀ 6:** Tồn tại số tự nhiên $n$ sao cho có vô hạn các số nguyên tố có thể viết dưới dạng một dãy nhị phân chứa đúng $n$ chữ số $1$ (số các số $0$ đứng giữa các số $1$, tất nhiên là không hạn chế).

Mặc dù nhờ những phương tiện của lý thuyết số hiện đại, điều khẳng định này vẫn chưa được chứng minh.

*(còn tiếp)*
