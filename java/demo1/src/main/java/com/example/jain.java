// package com.example;

// import java.sql.Connection;
// import java.sql.DriverManager;
// import java.sql.PreparedStatement;
// import java.sql.SQLException;
// import java.util.Scanner;

// public class jain {

//     public static void main1(String[] args) {

//         String url = "jdbc:sqlite:data/study.db";
//         String sql = "UPDATE book SET price = ? WHERE book_id = ?";

//         // Scanner와 DB 연결 자원을 try-with-resources로 안전하게 관리
//         try (Scanner sc = new Scanner(System.in);
//              Connection con = DriverManager.getConnection(url);
//              PreparedStatement ps = con.prepareStatement(sql)) {

//             // 1. 사용자에게 수정할 책의 ID와 변경할 가격 입력받기
//             System.out.print("수정할 책의 ID(book_id)를 입력하세요: ");
//             int bookId = sc.nextInt();

//             System.out.print("새로운 가격을 입력하세요: ");
//             int newPrice = sc.nextInt();

//             // 2. 입력받은 값을 SQL 물음표(?) 위치에 바인딩
//             ps.setInt(1, newPrice); // 첫 번째 ?: 변경할 price
//             ps.setInt(2, bookId);   // 두 번째 ?: 조건인 book_id

//             // 3. SQL 실행 및 결과 확인
//             int count = ps.executeUpdate();

//             if (count > 0) {
//                 System.out.println("✅ " + bookId + "번 책의 가격이 " + newPrice + "원으로 수정되었습니다. (" + count + "건)");
//             } else {
//                 System.out.println("⚠️ 해당 ID(" + bookId + ")를 가진 책이 존재하지 않습니다.");
//             }

//         } catch (SQLException e) {
//             System.err.println("❌ DB 처리 중 오류가 발생했습니다: " + e.getMessage());
//             e.printStackTrace();
//         }
//     }
// }