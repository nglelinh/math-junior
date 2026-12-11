---
layout: thtt_article
title: "Một số nghịch lí của xác suất: Nghịch lí De Méré"
slug: "12-nghich-li-de-mere"
section: "Toán học và Đời sống"
author: "Nguyễn Duy Tiến (ĐHKHTN–ĐHQG Hà Nội)"
issue: 278
month: "08"
year: 2000
magazine_pages: "23"
pages: "23"
lang: vi
permalink: /thtt/278/12-nghich-li-de-mere/
---

**Nghịch lí:** Khi tung 4 lần *một* con súc sắc cân đối thì xác suất để ít nhất một lần mặt 1 xuất hiện lớn hơn $1/2$. Trong lúc đó khi tung 24 lần *hai* con súc sắc cân đối thì xác suất để ít nhất một lần hai con đều xuất hiện mặt 1 bé hơn $1/2$. Điều này thật đáng ngạc nhiên, bởi vì khả năng nhận được một số 1 gấp 6 lần khả năng xuất hiện hai số 1, còn số 24 thì gấp 6 lần số 4.

**Giải thích:** Nếu tung *một* con súc sắc cân đối $k$ lần thì số khả năng có thể có bằng $6^k$. Trong số đó có $5^k$ số khả năng không xuất hiện mặt 1, và do đó xác suất để xuất hiện ít nhất một lần mặt 1 bằng:

$$P_k = 1 - \left(\frac{5}{6}\right)^k.$$

Dễ kiểm tra lại rằng $P_k > 1/2$ nếu $k \ge 4$.

Tương tự xác suất xuất hiện ít nhất một lần hai mặt 1 khi tung $k$ lần *hai* con súc sắc bằng:

$$Q_k = 1 - \left(\frac{35}{36}\right)^k.$$

$Q_k < 1/2$ với $k \le 24$ và $Q_k > 1/2$ với $k \ge 25$. Vì vậy "giá trị giới hạn" của số lần tung để xảy ra điều trên đối với *một* con súc sắc là $4$ và đối với *hai* con súc sắc là $25$.

## Chú thích

- Nghịch lí trên là thắc mắc của Đờ Mêrê (De Méré) khi trao đổi với Pascan (Pascal), nhà học giả vĩ đại của thế kỉ 17. Năm 1654 Pascal và Phecma (Fermat) cũng tìm ra cách giải thích trên. Tuy vậy, cách giải thích này không làm De Méré thỏa mãn vì ông cho rằng "không phù hợp với nguyên lí tỉ lệ của giá trị tiêu chuẩn". Năm 1718 Moavrơ (Moivre) đã chỉ ra rằng "Nguyên lí tỉ lệ của các giá trị tiêu chuẩn" khá gần với chân lí, bởi vì, nếu $p$ là xác suất của sự kiện nào đó, thì giá trị tiêu chuẩn $k$ có thể tìm từ phương trình $(1 - p)^x = 1/2$ (phương trình này có nghiệm nếu $0 < p < 1$), $k$ là số nguyên bé nhất lớn hơn $x$. Nghiệm của phương trình trên có dạng:
$$x = \frac{-\ln 2}{\ln(1 - p)} = \frac{\ln 2}{p + p^2/2 + \dots}$$
Từ đó suy ra rằng, nếu $p^2$ khá bé thì $x$ gần bằng $\ln 2 / p$, tức là $p$ giảm tỉ lệ với sự tăng của giá trị tiêu chuẩn. Nghịch lí trên nảy sinh vì $p = \dfrac{1}{6}$, nên $\dfrac{p^2}{2} = \dfrac{1}{72}$ chưa bé đến mức có thể bỏ qua được.
- Cacđanô (Cardano) cũng đã từng phạm sai lầm khi giải thích những vấn đề tương tự. Ông lập luận như sau: xác suất để có hai mặt 1 bằng $1/36$, vì vậy để với xác suất $1/2$ nhận được ít nhất một lần hai mặt 1 cần phải tung cặp súc sắc đúng 18 lần. Theo cách lập luận của ông thì nếu tung cặp súc sắc nhiều hơn 36 lần thì xác suất có ít nhất 1 lần xuất hiện hai mặt 1 sẽ lớn hơn 1. Điều này vô lí.
- Năm 1693 tức 40 năm sau khi đã tìm ra cách giải thích cho nghịch lí trên, Pêpy (Pepys, Chủ tịch hội Hoàng gia Anh từ 1684) đặt cho Niutơn (Newton) bài toán gần tương tự. Newton cũng đã tìm được lời giải đúng, nhưng Pepys cũng không thỏa mãn.

Bạn xem, những người tài giỏi như thế vẫn có thể giải thích không rõ ràng hoặc gặp sai lầm như thường, và rất có thể bạn cũng giống như Pepys không thỏa mãn với cách lí giải ở trên.

*(Theo Paradoxes in Probability Theory and Mathematical Statistics — Các nghịch lí trong lí thuyết xác suất và thống kê toán học — của Gábor J. Székely)*

## Đón đọc Toán học & Tuổi trẻ số 279

Đón chào năm học mới — một năm học bắc cầu nối hai bờ thiên niên kỉ, THTT số 279 sẽ mang tới:
- Về bộ sách giáo khoa Toán chỉnh lí hợp nhất của các lớp THPT.
- *Bảy vấn đề toán học của thế kỉ 21* — Bài viết của GS. Hà Huy Khoái trình bày rõ hơn về bảy điều bí ẩn đã nói tới ở số 278.
- Một tìm tòi của bạn Phạm Hồng Quân (lớp 12, THPT Nguyễn Trãi, Hải Dương) về các ước lượng trong tứ diện.
- Đề thi và đáp án môn Toán tuyển sinh ĐH Xây dựng và ĐH Luật Hà Nội năm 2000.
- Các chuyên mục thường kì. — *THTT*
