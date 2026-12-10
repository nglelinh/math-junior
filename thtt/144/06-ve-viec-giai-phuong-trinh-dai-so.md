---
layout: thtt_article
title: "Về việc giải phương trình đại số"
slug: "06-ve-viec-giai-phuong-trinh-dai-so"
section: "Lịch sử Toán học"
author: "Tạ Văn Tự"
issue: 144
month: "7–8"
year: 1985
magazine_pages: "14–15"
lang: vi
permalink: /thtt/144/06-ve-viec-giai-phuong-trinh-dai-so/
---

Phương trình đại số bậc $n$ là phương trình có dạng:

$$a_0 x^n + a_1 x^{n-1} + \dots + a_{n-1} x + a_n = 0, \qquad a_0 \ne 0.$$

Đối với các phương trình đại số bậc nhất và bậc 2, việc giải chúng đã được trình bày rất kỹ trong chương trình toán học phổ thông. Có điều đáng chú ý là, các cách giải các phương trình này người Babilon cách đây khoảng 4000 năm đã biết mặc dù khi đó người Babilon chưa biết dùng các ký hiệu bằng chữ như ta hiện nay mà phải diễn đạt bằng lời, phải mãi tới giữa thế kỷ 17, nhờ nhà bác học người Pháp là Đề Các (1596 – 1650) các ký hiệu đại số mới có dạng gần giống như ngày nay. Do nhu cầu thực tế đòi hỏi, sau khi biết cách giải phương trình bậc 2 người ta lại tập trung ngay vào nghiên cứu giải phương trình bậc 3. Khác với việc giải phương trình bậc 1 và bậc 2, việc tìm cách giải phương trình bậc 3 gặp phải khó khăn rất lớn và đã thu hút hầu hết các nhà toán học có tên tuổi thời đó. Phải mãi tới năm 1545, lần đầu tiên người ta mới được biết cách giải do Cacđanô (1501 – 1576) công bố. Các nhà nghiên cứu lịch sử toán học đã đi sâu tìm hiểu nguồn gốc người phát minh ra cách giải đặc sắc của phương trình bậc 3 này. Công lao chính của Cacđanô là đã chứng minh được mọi phương trình bậc 3 tổng quát

$$Ax^3 + Bx^2 + Cx + D = 0, \qquad A \ne 0 \tag{1}$$

đều được đưa về phương trình bậc 3 thu gọn dạng:

$$z^3 + pz + q = 0 \tag{2}$$

(bằng phép đổi biến $z = x + \dfrac{B}{3A}$), còn vấn đề cơ bản của việc giải phương trình bậc 3 là giải phương trình (2) thì lại thuộc về hai nhà toán học Phêrô (1465 – 1526) phát minh vào khoảng năm 1515 và nhà toán học TaTalia (1500 – 1557) phát minh vào khoảng năm 1535 độc lập với Phêrô. Như vậy từ khi tìm ra cách giải phương trình bậc 2 cho đến khi tìm ra cách giải phương trình bậc 3, loài người đã phải mất khoảng 3535 năm. Cách giải của Phêrô và TaTalia đối với phương trình (2) cơ bản như sau: Đặt $z = u + v$, từ (2) ta có phương trình:

$$u^3 + v^3 + (u + v)(3uv + p) + q = 0. \tag{3}$$

Phương trình (3) có 2 biến, nên để nghiệm của phương trình (3) được xác định ta đưa vào điều kiện là $3uv + p = 0$ hay $uv = -\dfrac{p}{3}$. Vậy để xác định $u, v$ ta giải hệ 2 phương trình 2 biến:

$$\begin{cases}
uv = -p/3, \\
u^3 + v^3 = -q.
\end{cases}$$

Giải hệ này, dùng định lý Viét ta đi đến giải phương trình bậc hai:

$$y^2 + qy - p^3/27 = 0 \quad (\text{với } u^3 = y)$$

và có

$$\begin{aligned}
u^3 &= -q/2 \pm \sqrt{q^2/4 + p^3/27}, \\
v^3 &= -q/2 \mp \sqrt{q^2/4 + p^3/27}
\end{aligned}$$

nếu $\Delta = q^2/4 + p^3/27 \ge 0$.

Vậy phương trình (2) có một nghiệm:

$$z_1 = \sqrt[3]{-q/2 + \sqrt{q^2/4 + p^3/27}} + \sqrt[3]{-q/2 - \sqrt{q^2/4 + p^3/27}}. \tag{4}$$

Khi đã biết một nghiệm, phương trình bậc 3 coi như đã được giải xong. Nhìn lại cách giải này ta thấy, việc nảy ra ý định đưa việc giải phương trình (2) về phương trình bậc 2 không khó bởi vì thời đó người ta mới chỉ biết giải phương trình bậc hai trở xuống, nên để giải phương trình bậc 3 không còn cách nào khác là đưa về các phương trình đã giải được. Điều đặc sắc ở cách giải này là cách biểu diễn một biến $z$ qua hai biến $u, v$ để chuyển từ phương trình một biến thành phương trình hai biến có nghiệm bất định rồi từ đó đưa ý định sáng tạo vào thể hiện qua điều kiện phụ của các biến $u, v$.

Việc hoàn thiện cách giải phương trình bậc 3 tức là ta luôn có (4) là nghiệm của phương trình (2) thì không thể thiếu được vai trò của số phức. Nếu không có số phức, có nhiều phương trình bậc 3, ví dụ: phương trình $x^3 - 19x + 30 = 0$ có 3 nghiệm $-5, 2, 3$ nhưng công thức (4) không biểu diễn được bởi vì $q^2/4 + p^3/27 < 0$ tức là với phương pháp ở trên không giải được phương trình $x^3 - 19x + 30 = 0$. Với sự tham gia của số phức, các nghiệm của phương trình bậc 3 dạng (2) được suy ra từ công thức (4) là:

$$\begin{aligned}
z_1 &= \sqrt[3]{-q/2 + \sqrt{q^2/4 + p^3/27}} + \sqrt[3]{-q/2 - \sqrt{q^2/4 + p^3/27}}, \\
z_2 &= \rho_1 \sqrt[3]{-q/2 + \sqrt{q^2/4 + p^3/27}} + \rho_2 \sqrt[3]{-q/2 - \sqrt{q^2/4 + p^3/27}}, \\
z_3 &= \rho_2 \sqrt[3]{-q/2 + \sqrt{q^2/4 + p^3/27}} + \rho_1 \sqrt[3]{-q/2 - \sqrt{q^2/4 + p^3/27}},
\end{aligned}$$

ở đó $\rho_1, \rho_2, \rho_3$ là các căn bậc 3 của số 1 cụ thể:

$$\rho_1 = -\frac{1}{2} + i\frac{\sqrt{3}}{2}; \qquad \rho_2 = -\frac{1}{2} - i\frac{\sqrt{3}}{2}; \qquad \rho_3 = 1.$$

Sau khi biết cách giải phương trình bậc 3, người ta lại đi tìm cách giải phương trình bậc 4. Vinh dự tìm ra cách giải phương trình bậc 4 thuộc về Pherari nhà đại số người Ý và là học trò của Cacđanô. Khoảng thời gian sau khi tìm ra cách giải phương trình bậc 3 (tính là năm 1515) đến khi công bố cách giải phương trình bậc 4 năm 1545 khoảng 30 năm. Khoảng thời gian này đối với một công trình nghiên cứu trong thời gian hiện nay là tương đối nhiều nhưng so với khoảng thời gian tìm ra cách giải phương trình bậc 3 thì lại rất ít. Bước vào giai đoạn tìm cách giải phương trình bậc 5, loài người đã có một lực lượng đông đảo các nhà toán học tài ba. Sau khoảng thời gian khá dài nghiên cứu phương pháp đại số giải phương trình bậc 5, không thành công, đến năm 1799 nhà toán học Rufini (1765 – 1822) người Ý đã công bố một công trình gây xúc động mạnh giới toán học lúc bấy giờ. Công trình của Rufini chỉ ra rằng: phương trình bậc 5 tổng quát không thể biểu diễn nghiệm của nó qua các hệ số của phương trình bằng sáu phép tính cộng, trừ, nhân, chia, nâng lên lũy thừa và phép khai căn, tức là không giải được phương trình bậc 5 tổng quát bằng phương pháp đại số. Rất tiếc trong cách chứng minh của Rufini còn phạm sai lầm và phải đến năm 1824 nhà toán học Aben (1802 – 1829) người Nauy mới chứng minh kết luận của Rufini một cách chặt chẽ. Một vấn đề nảy ra sau đó là nghiên cứu khả năng áp dụng phương pháp đại số vào giải các phương trình đại số bậc cao hơn 5 dạng tổng quát. Về vấn đề này, nhà toán học Galoa (1811 – 1832) người Pháp bằng phương pháp đặc biệt của mình đã chứng minh được rằng: mọi phương trình đại số bậc lớn hơn 4 tổng quát đều không giải được bằng phương pháp đại số và công bố vào năm 1830. Công trình này của Galoa phải gần 60 năm sau khi công bố và nhờ nhà toán học xuất chúng là Gooc Đăng viết giải thích lại, loài người mới hiểu được. Phương pháp của Galoa đóng vai trò quan trọng vào sự phát triển của môn đại số và đặc biệt là lý thuyết nhóm.

Với công trình của Galoa và nhu cầu cấp thiết của thực tế đòi hỏi tìm được nghiệm của phương trình đại số bậc tùy ý, trong thế kỷ thứ 19 hàng loạt các phương pháp giải gần đúng được ra đời và hoàn thiện như phương pháp dây cung, phương pháp Niutơn, phương pháp xấp xỉ liên tiếp... Các phương pháp gần đúng cho phép tìm được nghiệm của phương trình đại số bậc lớn tùy ý. Hơn thế, chúng còn giải được các phương trình không phải đại số. Với sự ra đời và phát triển của các lý thuyết thuật toán và các thế hệ máy tính điện tử hiện đại, các phương pháp giải gần đúng ngày càng có ưu điểm và vấn đề giải phương trình đại số được giải quyết trọn vẹn và thuận tiện.
